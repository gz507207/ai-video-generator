# AI Video Generator

使用 GitHub Actions 免费 GPU 生成视频。

## 功能

- ✅ 免费 T4 GPU
- ✅ 无需本地显卡
- ✅ 支持自定义参数
- ✅ 自动上传视频

## 使用方法

### 方法 1: GitHub Actions（推荐）

1. 克隆仓库
2. 推送到 GitHub
3. 进入 Actions 页面
4. 选择 "Generate Video"
5. 点击 "Run workflow"
6. 输入视频描述
7. 等待生成完成
8. 下载视频

### 方法 2: 本地运行

```bash
pip install -r requirements.txt
python generate.py
```

## 参数说明

| 参数 | 默认值 | 说明 |
|------|--------|------|
| prompt | a cat walking | 视频描述 |
| motion_bucket_id | 127 | 运动强度 (0-255) |
| num_frames | 14 | 帧数 (16-25) |

## 示例

在 Actions 页面输入：

```
prompt: a cat walking in the garden
motion_bucket_id: 150
num_frames: 14
```

## 注意事项

- 首次运行需要下载模型（约 5GB）
- 每次运行约 2-3 分钟
- 视频保存 7 天
