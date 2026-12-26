# -*- mode: python; coding: utf-8 -*-
#
# This file is used to generate a build configuration for a Kivy app.
#
[app]
# 应用名称
title = 天气预报 App
# 应用包名（用于 Android）
package.name = weather
# 应用包域（用于 Android 签名）
package.domain = org.example
# 应用源代码目录
source.dir = .
# 应用版本号
version = 1.0.0
# 应用要求
requirements = python3,kivy
# 应用图标（可选）
# icon.name = app.png
# 应用名称（用于 Android 应用商店）
name = 天气预报 App

# [android]
# Android 目标 API 版本
android.api = 33
android.sdk_build_tools = 30.0.3
# Android 最小 SDK 版本
minsdk = 21
# Android 开发工具包（NDK）版本
android.ndk = 25b
# 启用自动签名
auto_sign = True
# 签名证书路径（如果自动签名失败，需要手动指定）
# signed.d = /path/to/your/keystore

# [buildozer]
# 构建日志级别
log_level = 2
# 构建时是否显示 splash 屏幕
no_splash = False
# 构建时是否启用 debug 模式
debug = False
