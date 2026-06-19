"""
AI Video Generator - GitHub Actions 版本
使用 Stable Video Diffusion 生成视频
"""
import os
import torch
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import export_to_video
from PIL import Image
import gc

def main():
    # 获取配置
    prompt = os.environ.get("PROMPT", "a cat walking")
    motion_bucket_id = int(os.environ.get("MOTION_BUCKET_ID", "127"))
    num_frames = int(os.environ.get("NUM_FRAMES", "14"))
    
    print(f"Prompt: {prompt}")
    print(f"Motion Bucket ID: {motion_bucket_id}")
    print(f"Num Frames: {num_frames}")
    
    # 检查 GPU
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
        print(f"显存: {torch.cuda.get_device_properties(0).total_mem / 1024**3:.1f} GB")
    else:
        print("警告: 没有 GPU，将使用 CPU（速度会很慢）")
    
    # 清理显存
    gc.collect()
    torch.cuda.empty_cache() if torch.cuda.is_available() else None
    
    # 加载模型
    print("加载 Stable Video Diffusion 模型...")
    pipe = StableVideoDiffusionPipeline.from_pretrained(
        "stabilityai/stable-video-diffusion-img2vid-xt",
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
        variant="fp16" if torch.cuda.is_available() else None
    )
    
    if torch.cuda.is_available():
        pipe.to("cuda")
        pipe.enable_model_cpu_offload()
        pipe.enable_vae_slicing()
        pipe.enable_vae_tiling()
    
    # 创建输入图片（使用文字生成的图片）
    print("创建输入图片...")
    # 这里可以使用 Stable Diffusion 生成图片
    # 为了简化，我们创建一个渐变图片
    width, height = 512, 512
    image = Image.new("RGB", (width, height))
    pixels = image.load()
    
    for i in range(width):
        for j in range(height):
            # 创建渐变效果
            r = int(128 + 127 * (i / width))
            g = int(128 + 127 * (j / height))
            b = int(128 + 127 * ((i + j) / (width + height)))
            pixels[i, j] = (r, g, b)
    
    image.save("input_image.png")
    print("输入图片已保存")
    
    # 生成视频
    print("生成视频中...")
    generator = torch.manual_seed(42) if torch.cuda.is_available() else None
    
    frames = pipe(
        image,
        decode_chunk_size=8,
        generator=generator,
        num_inference_steps=25,
        motion_bucket_id=motion_bucket_id,
        fps=7
    ).frames[0]
    
    # 保存视频
    output_path = "output.mp4"
    export_to_video(frames, output_path, fps=7)
    print(f"视频已保存: {output_path}")
    
    # 显示第一帧
    frames[0].save("first_frame.png")
    print("第一帧已保存: first_frame.png")

if __name__ == "__main__":
    main()
