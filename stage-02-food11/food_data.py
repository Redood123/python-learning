from pathlib import Path

import torch
from PIL import Image
from torch.utils.data import Dataset
from torchvision import transforms
from torchvision.transforms.functional import pil_to_tensor


CLASSES = (
    "Bread", "Dairy product", "Dessert", "Egg", "Fried food", "Meat",
    "Noodles/Pasta", "Rice", "Seafood", "Soup", "Vegetable/Fruit",
)


class FoodImages(Dataset):
    """Read the class prefix of labeled Food-11 images."""

    def __init__(self, folder: Path, image_size: int, *, labeled: bool = True,
                 augment: bool = False):
        self.paths = sorted(
            path for path in folder.iterdir()
            if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg", ".png"}
        )
        if not self.paths:
            raise ValueError(f"No images in {folder}")

        self.labels = []
        for path in self.paths:
            if not labeled:
                self.labels.append(-1)
                continue
            prefix, separator, _ = path.stem.partition("_")
            if not separator or not prefix.isascii() or not prefix.isdecimal():
                raise ValueError(f"No class prefix in {path.name}")
            label = int(prefix)
            if not 0 <= label < len(CLASSES):
                raise ValueError(f"Class outside 0–10 in {path.name}")
            self.labels.append(label)

        self.resize = transforms.Resize((image_size, image_size))
        self.augment = augment
        # Keep resized pixels as uint8 so later epochs can skip JPEG decoding.
        self.cache = {}

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, index):
        if index not in self.cache:
            with Image.open(self.paths[index]) as image:
                self.cache[index] = pil_to_tensor(self.resize(image.convert("RGB")))
        pixels = self.cache[index]
        if self.augment and torch.rand(()).item() < 0.5:
            pixels = pixels.flip(-1)
        return pixels, self.labels[index]
