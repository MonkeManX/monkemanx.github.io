---
title: '{{ replace .File.ContentBaseName "_" " " }}'
date: {{ .Date }}
# Optional: when the photos were taken, shown instead of the date above
# taken: "October 2025"
draft: true
tags: ["Photography"]
# Heading on the Photos page: Places or Themes
group: Places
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
