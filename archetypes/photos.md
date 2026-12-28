---
title: '{{ replace .File.ContentBaseName "_" " " }}'
date: {{ .Date }}
draft: true
tags: ["Photography"]
# Folder inside assets/ (subfolders are included)
folder: {{ .File.ContentBaseName | lower }}
# Optional: file name of the cover image, otherwise the first image is used
cover: ""
# Optional: photos (or subfolders) to leave out of the album; articles can still show them
hide: []
# Optional: headings inside the album, each for one subfolder:
# sections:
#   - title: "Hettstedt, Saxony-Anhalt"
#     folder: hettstedt
---
