#!/bin/bash

# GitHub仓库推送脚本
# 使用方法：./push_to_github.sh YOUR_USERNAME

if [ -z "$1" ]; then
    echo "❌ 错误：请提供GitHub用户名"
    echo "使用方法: ./push_to_github.sh YOUR_USERNAME"
    echo ""
    echo "示例: ./push_to_github.sh kentmswood"
    exit 1
fi

USERNAME=$1
REPO_NAME="autonomous-alt-data-api-examples"
REPO_URL="https://github.com/${USERNAME}/${REPO_NAME}.git"

echo "🚀 准备推送到GitHub..."
echo "📦 仓库名称: ${REPO_NAME}"
echo "👤 用户名: ${USERNAME}"
echo "🔗 仓库URL: ${REPO_URL}"
echo ""

# 检查是否已有远程仓库
if git remote | grep -q "^origin$"; then
    echo "⚠️  已存在远程仓库 'origin'"
    read -p "是否删除并重新添加？(y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git remote remove origin
        echo "✅ 已删除旧的远程仓库"
    else
        echo "❌ 取消操作"
        exit 1
    fi
fi

# 添加远程仓库
echo "📡 添加远程仓库..."
git remote add origin "${REPO_URL}"

if [ $? -eq 0 ]; then
    echo "✅ 远程仓库添加成功"
else
    echo "❌ 添加远程仓库失败（可能已存在）"
    exit 1
fi

# 推送代码
echo ""
echo "📤 推送代码到GitHub..."
echo "⚠️  如果提示输入密码，请使用Personal Access Token（不是GitHub密码）"
echo ""

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 成功！代码已推送到GitHub！"
    echo ""
    echo "📋 下一步："
    echo "1. 访问: https://github.com/${USERNAME}/${REPO_NAME}"
    echo "2. 添加Topics标签"
    echo "3. 在RapidAPI文档中链接此仓库"
    echo "4. 在社交媒体分享"
else
    echo ""
    echo "❌ 推送失败"
    echo ""
    echo "可能的原因："
    echo "1. GitHub仓库尚未创建 - 请先在 https://github.com/new 创建仓库"
    echo "2. 认证失败 - 请使用Personal Access Token而不是密码"
    echo "3. 网络问题 - 请检查网络连接"
    echo ""
    echo "获取Token: https://github.com/settings/tokens"
fi

