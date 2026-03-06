# 封面图生成提示词

## 工具

使用 `image_generate` 工具生成封面图：

```bash
cd /root/.openclaw/workspace/skills/image-generate
python scripts/image_generate.py "提示词"
```

## 提示词结构

```
[主体描述], [风格], [构图], [光影], [质量]
```

## 主题类型模板

### 1. AI vs 权威机构

```
A dramatic illustration of artificial intelligence versus military/government power, 
featuring a glowing blue AI neural network brain on the left, 
facing a dark green military building/government institution silhouette on the right, 
digital data streams flowing between them representing conflict, 
cinematic lighting, professional editorial style, clean modern design
```

### 2. 科技突破/发布

```
A futuristic technology breakthrough scene, 
glowing holographic interface floating in dark space, 
blue and white neon lights, 
abstract data visualization, 
professional tech news cover style, 
clean minimal design, high quality render
```

### 3. 企业冲突/竞争

```
A conceptual illustration of tech company rivalry, 
two abstract corporate towers facing each other with lightning between them, 
dark blue and orange color scheme, 
dramatic stormy sky background, 
business magazine cover style, professional quality
```

### 4. 人物/CEO特写

```
A professional portrait illustration of a tech CEO silhouette, 
backlit with digital elements, 
dark background with blue accent lights, 
modern editorial style, 
clean composition, high quality
```

### 5. 数据/趋势

```
An abstract data visualization cover, 
floating charts and graphs in 3D space, 
gradient blue to purple colors, 
glowing particles, 
professional financial/tech magazine style, 
modern clean design
```

## 配色方案

| 主题 | 主色 | 辅色 | 背景 |
|------|------|------|------|
| AI vs 政府 | 蓝色 #4A90E2 | 军绿 #4A5D23 | 深色 |
| 科技突破 | 青色 #00D4AA | 白色 | 深空黑 |
| 企业冲突 | 橙红 #FF6B35 | 深蓝 #004E89 | 暗色 |
| 数据趋势 | 紫色 #9B59B6 | 蓝色 #3498DB | 渐变 |

## 质量增强词

添加到所有提示词末尾：

```
professional quality, high detail, clean composition, 
editorial illustration style, 16:9 aspect ratio
```

## 示例

### Anthropic vs 五角大楼

```
A dramatic illustration of artificial intelligence versus military power, 
featuring a sleek AI neural network brain glowing with blue and white light on the left side, 
facing a dark green military pentagon building silhouette on the right side, 
with digital particles and data streams flowing between them, 
representing conflict between technology ethics and national security, 
cinematic lighting, professional news editorial style, 
clean modern design, 16:9 aspect ratio
```

### OpenAI 新模型发布

```
A futuristic AI technology showcase, 
glowing neural network visualization floating in dark space, 
blue and cyan neon lights forming abstract brain patterns, 
particles of light representing data flow, 
professional tech news cover style, 
minimal clean design, high quality render, 16:9 aspect ratio
```
