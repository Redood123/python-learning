import argparse
import csv
import json
import random
from collections import Counter
from pathlib import Path

import torch
from PIL import Image, ImageDraw, ImageFont, ImageOps
from torch.utils.data import DataLoader

from food_data import CLASSES, FoodImages
from train import FoodCNN


def predict(model, dataset, device):
    predictions = []
    with torch.inference_mode():
        for images, _ in DataLoader(dataset, batch_size=64):
            scores = model(images.to(device, dtype=torch.float32).div_(255))
            predictions.extend(scores.argmax(dim=1).tolist())
    return predictions


def summarize(labels, predictions, checkpoint_epoch):
    pairs = Counter(zip(labels, predictions))
    correct = sum(pairs[index, index] for index in range(len(CLASSES)))
    confusions = [(count, actual, predicted) for (actual, predicted), count
                  in pairs.items() if actual != predicted]
    return {
        "checkpoint_epoch": checkpoint_epoch,
        "images": len(labels),
        "correct": correct,
        "accuracy": correct / len(labels),
        "per_class": [
            {"category": name, "correct": pairs[index, index], "images": labels.count(index)}
            for index, name in enumerate(CLASSES)
        ],
        "most_common_errors": [
            {"actual": CLASSES[actual], "predicted": CLASSES[predicted], "images": count}
            for count, actual, predicted in sorted(confusions, reverse=True)[:5]
        ],
    }


def save_examples(dataset, predictions, output):
    indices = list(range(len(predictions)))
    random.Random(42).shuffle(indices)
    correct = [i for i in indices if dataset.labels[i] == predictions[i]][:4]
    wrong = [i for i in indices if dataset.labels[i] != predictions[i]][:4]
    examples = correct + wrong
    columns, tile_width, tile_height = 4, 240, 222
    rows = (len(examples) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * tile_width, 66 + rows * tile_height), "#f3f5f8")
    draw = ImageDraw.Draw(sheet)
    title_font = ImageFont.load_default(size=24)
    label_font = ImageFont.load_default(size=15)
    draw.text((12, 8), "Food-11 validation examples", font=title_font, fill="#182136")
    draw.text((12, 39), "Up to four correct and four incorrect examples, sampled with seed 42",
              font=label_font, fill="#465169")
    for position, index in enumerate(examples):
        x = position % columns * tile_width + 12
        y = position // columns * tile_height + 66
        path = dataset.paths[index]
        with Image.open(path) as photo:
            preview = ImageOps.contain(photo.convert("RGB"), (216, 145))
        draw.rectangle((x, y, x + 215, y + 144), fill="#e2e7ef")
        sheet.paste(preview, (x + (216 - preview.width) // 2, y + (145 - preview.height) // 2))
        actual = dataset.labels[index]
        predicted = predictions[index]
        draw.text((x, y + 148), f"True: {CLASSES[actual]}", font=label_font, fill="#182136")
        color = "#176444" if actual == predicted else "#9d3629"
        draw.text((x, y + 168), f"Pred: {CLASSES[predicted]}", font=label_font, fill=color)
        draw.text((x, y + 188), path.name, font=label_font, fill="#465169")
    sheet.save(output, quality=89)


def main():
    parser = argparse.ArgumentParser(description="Evaluate a Food-11 checkpoint and predict test labels")
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    torch.set_num_threads(6)
    saved = torch.load(args.checkpoint, map_location=device, weights_only=True)
    model = FoodCNN().to(device)
    model.load_state_dict(saved["weights"])
    model.eval()
    args.output.mkdir(parents=True, exist_ok=True)

    validation = FoodImages(args.data / "validation", saved["image_size"])
    val_predictions = predict(model, validation, device)
    summary = summarize(validation.labels, val_predictions, saved["epoch"])
    if abs(summary["accuracy"] - saved["valid_accuracy"]) > 1 / len(validation):
        raise RuntimeError("Recomputed validation accuracy differs from the saved checkpoint")
    (args.output / "validation.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    save_examples(validation, val_predictions, args.output / "validation-examples.jpg")
    print(f"Validation: {summary['correct']}/{summary['images']} ({summary['accuracy']:.2%})", flush=True)

    test = FoodImages(args.data / "test", saved["image_size"], labeled=False)
    test_predictions = predict(model, test, device)
    with (args.output / "test_predictions.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("Id", "Category"))
        writer.writerows((path.stem, label) for path, label in zip(test.paths, test_predictions))
    print(f"Test predictions: {len(test_predictions)}", flush=True)


if __name__ == "__main__":
    main()
