# PaddleOCR-Sample

这是一个最小化的 PaddleOCR 测试示例，用于快速验证本地环境是否可以正常调用 `paddleocr` 对图片进行识别。

## 环境准备

```shell
py -m pip install paddleocr -i https://mirrors.aliyun.com/pypi/simple
```

## 运行测试

将待识别图片放在项目根目录，并命名为 `test.png`，然后执行：

```shell
py app.py
```

程序会输出识别结果到终端。

## 说明

- `app.py`：PaddleOCR 简单测试入口
- `test.png`：默认测试图片
