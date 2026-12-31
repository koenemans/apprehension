---
title: Installing the theme
description: Six steps from an empty folder to a working blog with this theme.
date: 2026-12-30T11:00:00+01:00
tags:
  - hugo
  - installation
---

This post takes you from an empty folder to a working blog. All you need is a terminal and a text editor.

<!--more-->

## What you need

- [Hugo](https://gohugo.io/installation/) version 0.160 or later
- [Git](https://git-scm.com/)

Check which version of Hugo you have:

```sh
hugo version
```

On Windows, use Git Bash for the commands in this post.

## Step 1: create a site

```sh
hugo new project my-blog
cd my-blog
git init
```

If you already have a site, go to its folder and start at step 2.

## Step 2: get the theme

Add the theme as a Git submodule. This keeps it separate from your own files and lets you update it later.

```sh
site=https://github.com
repo=$site/koenemans/apprehension.git
git submodule add $repo \
  themes/apprehension
```

## Step 3: configure the site

Replace the contents of `hugo.toml` with these settings. Change `baseURL` and `title` to your own. If you already have a site, add only the lines that are missing.

```toml
baseURL = 'https://example.org/'
title = 'My blog'
locale = 'en-US'
defaultContentLanguage = 'en'
theme = 'apprehension'
```

The value of `theme` is the name of the folder in `themes`. The `locale` tells a screen reader which language the page is written in. For a Dutch blog, use `nl-NL` and `nl`.

## Step 4: copy the Markdown settings

Hugo does not take the settings for Markdown from a theme. So copy them from the example site to your own site.

```sh
cd themes/apprehension
cp -r exampleSite/config ../..
cd ../..
```

You now have the file `config/_default/markup.toml`. Hugo reads it together with your `hugo.toml`. The settings do two things:

- An image on its own with a title gets a valid caption.
- Task lists are off, because their checkboxes have no name for a screen reader.

## Step 5: add a menu

```toml
[[menus.main]]
name = 'Posts'
pageRef = '/posts'
weight = 10

[[menus.main]]
name = 'Tags'
pageRef = '/tags'
weight = 20
```

The lowest `weight` comes first.

## Step 6: write and view a post

```sh
hugo new content posts/first.md
hugo server -D
```

Open the address that appears in the terminal. With `-D` you also see drafts. Remove `draft = true` from the post when it is ready to go online. [How Markdown works](/posts/how-markdown-works/) explains how to format the text.

When the post is ready, build the site:

```sh
hugo
```

The files for your web server are then in the `public` folder.

## Updating the theme

```sh
git submodule update --remote \
  themes/apprehension
```

Then check your site with `hugo server` before you put it online.
