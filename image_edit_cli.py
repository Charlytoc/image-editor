import argparse
import os
from PIL import Image
import torch
from diffusers import QwenImageEditPipeline

def main():
    parser = argparse.ArgumentParser(description="Edit images with Qwen-Image-Edit")
    parser.add_argument("--image", "-i", required=True, help="Path to the input image")
    parser.add_argument("--prompt", "-p", required=True, help="Edit prompt (what you want to change)")
    parser.add_argument("--output", "-o", default="output_image_edit.png", help="Path to save the edited image")
    parser.add_argument("--steps", "-s", type=int, default=50, help="Number of inference steps (default: 50)")
    parser.add_argument("--seed", type=int, default=0, help="Random seed (default: 0)")
    args = parser.parse_args()

    print("Loading model... (this may take a while the first time)")
    pipeline = QwenImageEditPipeline.from_pretrained("Qwen/Qwen-Image-Edit")
    pipeline.to(torch.bfloat16)
    pipeline.to("cuda" if torch.cuda.is_available() else "cpu")
    pipeline.set_progress_bar_config(disable=None)

    image = Image.open(args.image).convert("RGB")
    inputs = {
        "image": image,
        "prompt": args.prompt,
        "generator": torch.manual_seed(args.seed),
        "true_cfg_scale": 4.0,
        "negative_prompt": " ",
        "num_inference_steps": args.steps,
    }

    print(f"Editing image: {args.image}")
    with torch.inference_mode():
        output = pipeline(**inputs)
        output_image = output.images[0]
        output_image.save(args.output)
        print(f"Image saved at {os.path.abspath(args.output)}")

if __name__ == "__main__":
    main()
