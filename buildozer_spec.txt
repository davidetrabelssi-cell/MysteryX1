[app]

# (str) Title of your application
title = MYSTERY X

# (str) Package name
package.name = mysteryx

# (str) Package domain
package.domain = com.mysteryx

# (str) Source code directory
source.dir = .

# (str) Application version
version = 1.0.0

# (str) Source file patterns
source.include_exts = py,png,jpg,kv,atlas,txt,json

# (str) Application requirements
requirements = python3,kivy

# (str) Supported orientation
orientation = portrait

# (bool) Fullscreen
fullscreen = 0

# (str) Android entry point
android.entrypoint = org.kivy.android.PythonActivity

# (str) Android API target
android.api = 35

# (str) Android minimum API
android.minapi = 23

# (str) Android architecture
android.archs = arm64-v8a, armeabi-v7a

# (bool) Android auto backup
android.allow_backup = True

# (str) Presplash
presplash.filename = %(source.dir)s/presplash.png

# (str) Icon
icon.filename = %(source.dir)s/icon.png

# (str) Android permissions
android.permissions =

# (str) Android application metadata
android.meta_data =

# (str) Android services
services =

# (str) Log level
log_level = 2

# (str) Warn if requirements are not available
warn_on_root = 1


[buildozer]

# (str) Build directory
build_dir = .buildozer

# (str) Output directory
bin_dir = bin

# (str) Log level
log_level = 2
