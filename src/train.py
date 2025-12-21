import argparse
import torch
# from src.data import dataset_loader
# from src.models import model_definitions

def train(args):
    print(f"Starting training on {args.dataset}")
    print(f"Data root: {args.data_root}")
    print(f"Model: {args.model}")
    print(f"Epochs: {args.epochs}")
    
    # TODO: Implement training loop
    # 1. Load Datasets
    # 2. Initialize Model
    # 3. specific loop
    
    print("Training finished (placeholder).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="VoxSense Training")
    parser.add_argument("--dataset", type=str, default="crema-d", help="Dataset name")
    parser.add_argument("--data_root", type=str, required=True, help="Path to dataset root")
    parser.add_argument("--batch_size", type=int, default=32, help="Batch size")
    parser.add_argument("--epochs", type=int, default=50, help="Number of epochs")
    parser.add_argument("--lr", type=float, default=1e-3, help="Learning rate")
    parser.add_argument("--model", type=str, default="crnn", help="Model architecture")
    parser.add_argument("--output_dir", type=str, default="experiments/run", help="Output directory")

    args = parser.parse_args()
    train(args)
