#!/usr/bin/env bash
set -euo pipefail
echo "[1/3] Python 版本：$(python --version)"
echo "[2/3] 虚拟环境：${VIRTUAL_ENV:-未激活}"
echo "[3/3] 目录：$(pwd)"
echo "setup.sh 执行成功"
