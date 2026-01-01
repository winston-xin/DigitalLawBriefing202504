# Digital Law Briefing 2025 Q4 - 部署指南

## 项目概述

本项目是辽宁省律师协会数字法治与数字经济专业委员会发布的2025年第4期数字政策与法规简报，专注于"数据基础设施建设与行业数字化深化应用"主题。

## 部署方式

### 🚀 快速部署（推荐）

#### 步骤1：创建GitHub仓库
1. 登录GitHub账户
2. 点击右上角的 "+" 按钮，选择 "New repository"
3. 仓库名称建议：`DigitalLawBriefing202504`
4. 设置为Public（公开仓库）
5. 不要勾选 "Initialize this repository with a README"
6. 点击 "Create repository"

#### 步骤2：上传文件
1. 克隆仓库到本地：
   ```bash
   git clone https://github.com/[your-username]/DigitalLawBriefing202504.git
   cd DigitalLawBriefing202504
   ```
2. 将本文件夹中的所有文件复制到克隆的仓库目录中
3. 提交并推送：
   ```bash
   git add .
   git commit -m "Initial commit - Digital Law Briefing 2025 Q4"
   git push origin main
   ```

#### 步骤3：启用GitHub Pages
1. 进入仓库页面，点击 "Settings" 选项卡
2. 在左侧菜单中找到 "Pages"
3. Source 选择 **"Deploy from a branch"**
4. Branch 选择 **"main"** 或 **"master"**
5. Folder 选择 **"/ (root)"**
6. 点击 **"Save"**
7. 等待几分钟，页面会显示部署成功的消息和网站链接

### ⚡ 自动部署（GitHub Actions）

项目已配置GitHub Actions，支持自动部署：

1. **上传文件**：将所有文件推送到GitHub仓库
2. **自动触发**：GitHub Actions会自动运行部署流程
3. **查看状态**：在 **Actions** 标签页查看部署进度
4. **访问网站**：部署完成后访问 `https://[username].github.io/DigitalLawBriefing202504/`

### 📁 关键文件说明

- `.nojekyll`：告诉GitHub Pages跳过Jekyll处理，直接服务静态文件
- `_config.yml`：Jekyll配置文件（可选，本项目主要使用纯HTML）
- `404.html`：自定义404错误页面
- `index.html`：主页文件
- `README.md`：项目说明文档

## 本地预览

### 方法1：直接打开
直接在浏览器中双击 `index.html` 文件即可预览。

### 方法2：使用Python服务器
```bash
# Python 3
python -m http.server 8000
# 然后在浏览器中访问 http://localhost:8000

# Python 2
python -m SimpleHTTPServer 8000
```

### 方法3：使用Node.js
```bash
# 安装serve工具（如果尚未安装）
npm install -g serve

# 启动服务器
serve .
# 然后访问 http://localhost:3000
```

### 方法4：使用PHP
```bash
php -S localhost:8000
# 然后访问 http://localhost:8000
```

## 自定义配置

### 修改网站标题和描述
编辑 `index.html` 文件中的以下部分：
- `<title>` 标签：网页标题
- `<meta name="description">`：网页描述
- `<meta name="keywords">`：关键词

### 修改主题颜色
在 `index.html` 的CSS部分修改渐变色：
```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

### 添加新的政策文件
1. 将文件放入相应目录
2. 在 `index.html` 的对应分类中添加文件链接
3. 在JavaScript的 `allFiles` 数组中添加文件信息
4. 更新分类的文件计数

## 故障排除

### 常见问题

**Q: GitHub Pages部署后显示404错误**
A: 
1. 检查仓库设置中的Pages配置是否正确
2. 确保选择了正确的分支和文件夹
3. 等待几分钟后刷新页面
4. 检查仓库是否为Public

**Q: 页面样式显示异常**
A: 
1. 确保所有CSS代码都在同一文件中
2. 检查文件路径是否正确
3. 清除浏览器缓存后重新加载

**Q: 搜索功能不工作**
A: 
1. 检查JavaScript代码是否正确加载
2. 打开浏览器开发者工具查看控制台错误
3. 确保所有文件都在同一目录下

**Q: 大文件无法上传**
A: 
1. GitHub单文件限制为100MB
2. 超过限制的文件需要使用Git LFS
3. 考虑压缩文件或使用外部存储服务

**Q: 中文文件名显示乱码**
A: 
1. 尽量使用英文文件名
2. 确保HTML文件使用UTF-8编码
3. 在HTML头部添加：`<meta charset="UTF-8">`

### 性能优化建议

1. **压缩图片**：使用工具压缩PNG/JPG图片
2. **合并CSS/JS**：减少HTTP请求数量
3. **启用缓存**：利用GitHub Pages的CDN缓存
4. **懒加载**：对大量图片使用懒加载技术
5. **代码分割**：将大型JavaScript文件分割

## 更新维护

### 添加新政策文件
1. 将新文件放入目录
2. 更新 `index.html` 中的文件列表
3. 更新 `README.md` 中的文件统计
4. 提交更改并推送到GitHub

### 修改内容
1. 直接编辑相应的HTML文件
2. 更新时间戳和相关信息
3. 测试本地预览效果
4. 提交更改

## 技术支持

如遇到技术问题，可以：
1. 查看GitHub Pages官方文档
2. 检查浏览器开发者工具的错误信息
3. 联系技术支持团队

## 许可证

© 2025 辽宁省律师协会数字法治与数字经济专业委员会

本项目采用MIT许可证开源。