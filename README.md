# AI Video Generator

使用 GitHub Actions 免费 GPU 生成视频。

## 功能

- ✅ 免费 T4 GPU
- ✅ 无需本地显卡
- ✅ 支持自定义参数
- ✅ 自动上传视频

## 使用方法 (How to Use)

### 方法 1: GitHub Actions（推荐 / Recommended）

1. Clone the repository / 克隆仓库
2. Push to GitHub / 推送到 GitHub
3. Go to Actions page / 进入 Actions 页面
4. Select "Generate Video" / 选择 "Generate Video"
5. Click "Run workflow" / 点击 "Run workflow"
6. Enter video description / 输入视频描述
7. Wait for completion / 等待生成完成
8. Download video / 下载视频

### 方法 2: 本地运行 (Local Run)

```bash
pip install -r requirements.txt
python generate.py
```

## 参数说明 (Parameters)

| Parameter / 参数 | Default / 默认值 | Description / 说明 |
|------------------|------------------|-------------------|
| prompt | a cat walking | 视频描述 / Video description |
| motion_bucket_id | 127 | 运动强度 0-255 / Motion intensity |
| num_frames | 14 | 帧数 16-25 / Number of frames |

## 示例 (Example)

在 Actions 页面输入 / Enter in Actions page:

```
prompt: a cat walking in the garden
motion_bucket_id: 150
num_frames: 14
```

## 注意事项 (Notes)

- 首次运行需要下载模型（约 5GB）/ First run downloads model (~5GB)
- 每次运行约 2-3 分钟 / Each run takes ~2-3 minutes
- 视频保存 7 天 / Video saved for 7 days
