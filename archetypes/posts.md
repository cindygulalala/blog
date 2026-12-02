---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
# 写完后改为 false 才会发布
draft: true
# 分类别名：evaluation-report（评测报告）、news-insights（评测洞察）、movebench、expert、uncategorized
categories: ["uncategorized"]
tags: []
# 列表页显示的摘要；留空时取正文前 120 个字符
summary: ""
---
