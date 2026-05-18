# 汽车满意度分析系统 — Vercel 部署指南

## 前提条件

- 本系统为纯前端应用（USE_MOCK_DATA = true），不依赖后端数据库，可独立运行
- 需要有一个 GitHub / GitLab / Bitbucket 账号（用于 Vercel 登录）
- 需要安装 Node.js（Vercel CLI 依赖）

---

## 步骤 1：安装 Vercel CLI

打开终端（CMD 或 PowerShell），执行：

```
npm install -g vercel
```

安装完成后验证：

```
vercel --version
```

---

## 步骤 2：登录 Vercel

在项目根目录（`数据库应用系统/`）打开终端，执行：

```
vercel login
```

浏览器会自动打开 Vercel 登录页面，选择 **"Continue with GitHub"**（用 GitHub 登录最方便），按提示完成授权。

登录成功后，终端会显示 "Congratulations! You are now logged in."

---

## 步骤 3：部署到 Vercel

在项目根目录执行：

```
vercel --prod
```

如果是第一次部署，Vercel 会问你几个问题：
- **Set up and deploy?** → 输入 `Y` 回车
- **Which scope?** → 选择你的个人账号
- **Link to existing project?** → 输入 `N` 回车
- **Project name?** → 直接回车使用默认名称（或自定义，如 `car-survey-system`）
- **In which directory is your code?** → 直接回车（当前目录）
- **Want to modify these settings?** → 输入 `N` 回车

Vercel 会自动检测项目根目录的 `vercel.json` 配置文件并进行部署。

---

## 步骤 4：获取公网链接

部署完成后，终端会显示类似信息：

```
Production: https://car-survey-system-xxxx.vercel.app [2s]
```

记下这个链接（格式：`https://xxx.vercel.app`），这就是你的**永久公网链接**，可以发给任何人访问！

> 每次修改 `frontend/index.html` 后，重新运行 `vercel --prod` 即可更新线上版本。

---

## 步骤 5：生成二维码

在项目根目录执行：

```
pip install qrcode[pil]
python generate_qrcode.py
```

粘贴你的系统链接（如 `https://car-survey-system-xxxx.vercel.app`），回车。

即可在项目根目录得到 `我的系统二维码.png`，用微信扫码即可在手机上打开系统！

---

## 常见问题

**Q: 部署后打开链接显示空白？**
A: 检查 `vercel.json` 是否在项目根目录，内容是否正确。可以运行 `vercel logs` 查看日志。

**Q: 修改了代码如何更新线上版本？**
A: 修改 `frontend/index.html` 后，在根目录重新运行 `vercel --prod` 即可。

**Q: 可以绑定自己的域名吗？**
A: 可以。在 Vercel 控制台 (vercel.com) → 你的项目 → Settings → Domains，添加自己的域名，按提示配置 DNS 即可。

**Q: 想关闭 Mock 模式连接真实数据库？**
A: 修改 `frontend/index.html` 中的 `USE_MOCK_DATA` 为 `false`，然后在 Vercel 项目中配置环境变量（Settings → Environment Variables）填入数据库连接信息，并确保后端 API 也部署到公网。
