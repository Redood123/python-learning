import argparse
import csv
import random
import time
from pathlib import Path

import torch
from torch import nn
from torch.utils.data import DataLoader, Subset

from food_data import CLASSES, FoodImages


class FoodCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1),
            nn.BatchNorm2d(16),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.AdaptiveAvgPool2d((2, 2)),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 2 * 2, len(CLASSES)),
        )

    def forward(self, pixels):
        return self.classifier(self.features(pixels))


def run_epoch(model, batches, loss_fn, device, optimizer=None):
    training = optimizer is not None
    model.train(training)
    loss_sum = 0.0
    correct = 0
    count = 0
    with torch.set_grad_enabled(training):
        for images, labels in batches:
            inputs = images.to(device, dtype=torch.float32).div_(255)
            labels = labels.to(device)
            if training:
                optimizer.zero_grad(set_to_none=True)
            scores = model(inputs)
            loss = loss_fn(scores, labels)
            if not torch.isfinite(loss):
                raise RuntimeError("Loss is not finite")
            if training:
                loss.backward()
                optimizer.step()
            loss_sum += loss.item() * len(labels)
            correct += (scores.argmax(dim=1) == labels).sum().item()
            count += len(labels)
    return loss_sum / count, correct / count


def get_args():
    parser = argparse.ArgumentParser(description="Train a small Food-11 classifier")
    parser.add_argument("--data", type=Path, required=True, help="Folder containing training and validation")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--epochs", type=int, default=6)
    parser.add_argument("--image-size", type=int, default=64)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--threads", type=int, default=6)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--lr", type=float, default=0.001)
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    parser.add_argument("--augment", action="store_true", help="Flip training images at random")
    parser.add_argument("--smoke", action="store_true", help="Run one training and one validation batch")
    args = parser.parse_args()
    if min(args.epochs, args.batch_size, args.threads) < 1 or args.image_size < 16 or args.lr <= 0:
        parser.error("Use positive training settings and an image size of at least 16")
    return args


def main():
    args = get_args()
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    torch.set_num_threads(args.threads)
    cuda_available = torch.cuda.is_available()
    if args.device == "cuda" and not cuda_available:
        raise RuntimeError("This PyTorch environment cannot use CUDA")
    device = "cuda" if args.device == "cuda" or (args.device == "auto" and cuda_available) else "cpu"

    training = FoodImages(args.data / "training", args.image_size, augment=args.augment)
    validation = FoodImages(args.data / "validation", args.image_size)
    if args.smoke:
        rng = random.Random(args.seed)
        training = Subset(training, rng.sample(range(len(training)), min(args.batch_size, len(training))))
        validation = Subset(validation, rng.sample(range(len(validation)), min(args.batch_size, len(validation))))

    order = torch.Generator().manual_seed(args.seed)
    train_batches = DataLoader(training, args.batch_size, shuffle=True, generator=order)
    valid_batches = DataLoader(validation, args.batch_size)
    model = FoodCNN().to(device)
    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    print(f"PyTorch {torch.__version__} | device={device} | train={len(training)} | valid={len(validation)}", flush=True)

    if args.smoke:
        images, labels = next(iter(valid_batches))
        model.eval()
        with torch.inference_mode():
            scores = model(images.to(device, dtype=torch.float32).div_(255))
        assert scores.shape == (len(labels), len(CLASSES))
        assert 0 <= labels.min().item() <= labels.max().item() < len(CLASSES)
        initial_weight = model.features[0].weight.detach().clone()
        train_loss, _ = run_epoch(model, train_batches, loss_fn, device, optimizer)
        valid_loss, _ = run_epoch(model, valid_batches, loss_fn, device)
        assert not torch.equal(initial_weight, model.features[0].weight)
        print(f"Batch {tuple(images.shape)}, scores {tuple(scores.shape)}, "
              f"loss {train_loss:.4f}/{valid_loss:.4f}, weights updated", flush=True)
        return

    args.output.mkdir(parents=True, exist_ok=True)
    best_accuracy = -1.0
    with (args.output / "metrics.csv").open("w", newline="", encoding="utf-8") as file:
        report = csv.writer(file)
        report.writerow(("epoch", "train_loss", "train_accuracy", "valid_loss", "valid_accuracy", "seconds"))
        for epoch in range(1, args.epochs + 1):
            start = time.perf_counter()
            train_loss, train_accuracy = run_epoch(model, train_batches, loss_fn, device, optimizer)
            valid_loss, valid_accuracy = run_epoch(model, valid_batches, loss_fn, device)
            seconds = time.perf_counter() - start
            report.writerow((epoch, train_loss, train_accuracy, valid_loss, valid_accuracy, round(seconds, 2)))
            file.flush()
            print(f"Epoch {epoch}/{args.epochs} | train loss {train_loss:.4f}, acc {train_accuracy:.2%} | "
                  f"valid loss {valid_loss:.4f}, acc {valid_accuracy:.2%} | {seconds:.1f}s", flush=True)
            if valid_accuracy > best_accuracy:
                best_accuracy = valid_accuracy
                torch.save(
                    {"weights": model.state_dict(), "image_size": args.image_size,
                     "epoch": epoch, "valid_accuracy": valid_accuracy},
                    args.output / "best.pt",
                )


if __name__ == "__main__":
    main()
