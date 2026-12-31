---
title: How Markdown works
description: The basics of Markdown, with what you type and what the reader gets.
date: 2026-12-30T10:00:00+01:00
toc: true
tags:
  - markdown
  - writing
---

Markdown is plain text with a few punctuation marks that show the structure. You write in an ordinary text file with the extension `.md`, and Hugo turns it into HTML. This post follows the topics of [Markdown basics on markdown.org](https://markdown.org/basics/). Most sections first show what you type and then the result.

<!--more-->

## Blocks and text

A Markdown file is made of blocks, such as paragraphs, headings and lists. A blank line separates two blocks. Within a block you can mark parts of the text, for example as a link or as code.

## Headings

Start a line with one or more hash signs and a space. The number of hash signs sets the level, from 1 to 6.

```markdown
## Chapter
### Section
#### Subsection
```

In this theme, the title of a post is already the level 1 heading. So start with two hash signs in your text, and do not skip a level. People who use a screen reader can then move through the post from heading to heading.

## Paragraphs and line breaks

A blank line starts a new paragraph. A single line break counts as a space.

```markdown
These two lines
form one paragraph.

This is a new paragraph.
```

The result:

These two lines
form one paragraph.

This is a new paragraph.

To continue on a new line within a paragraph, end the line with a backslash or with two spaces. This suits an address or a poem.

```markdown
1 Village Street\
Exampletown
```

The result:

1 Village Street\
Exampletown

## Emphasis

Put asterisks directly around the words. Underscores work too.

```markdown
This is *emphasis*.
This is **important**.
This is ***both***.
This is ~~outdated~~.
```

The result:

- This is *emphasis*.
- This is **important**.
- This is ***both***.
- This is ~~outdated~~.

Strikethrough is not part of the original Markdown, but Hugo supports it. Markdown has no syntax of its own for underlining or colour.

## Lists

Use a hyphen for a list without an order. An asterisk or a plus sign works too.

```markdown
- Apples
- Pears
  - Conference
  - Comice
- Plums
```

The result:

- Apples
- Pears
  - Conference
  - Comice
- Plums

If the order matters, use numbers with a full stop.

```markdown
1. Boil the water.
2. Make the tea.
3. Wait three minutes.
```

The result:

1. Boil the water.
2. Make the tea.
3. Wait three minutes.

Indent a nested list until it lines up with the text of the item above it. That takes two spaces after a hyphen and three after `1.`.

## Links

Put the link text in square brackets and the address in parentheses.

```markdown
Read the [documentation][hugo].
Go to [Lists](#lists).

[hugo]: https://gohugo.io/
```

The result:

Read the [documentation][hugo].
Go to [Lists](#lists).

[hugo]: https://gohugo.io/

The first link uses a label. The address stands on its own, so you can use it more than once. The second link jumps to a heading on the same page. Hugo makes that address from the text of the heading, in lower case and with hyphens instead of spaces.

A bare address in angle brackets, such as `<https://gohugo.io/>`, also becomes a link. Descriptive link text is usually better, because it tells the reader where the link goes.

## Images

An image looks like a link with an exclamation mark in front. The square brackets hold the alternative text.

```markdown
![Sun over two hills](sun.png)
```

If you add a title, this theme turns it into a caption.

```markdown
![Sun over hills](sun.png "Morning")
```

The result:

![A yellow sun above two green hills, under a light blue sky](sun.png "A morning in the hills")

The alternative text replaces the image for people who cannot see it. So describe what the reader needs to know. If an image is only decoration, leave the brackets empty: `![](line.png)`.

## Code

Put code within a sentence between backticks, such as `hugo server`. For a block, use three backticks on a line of their own, with the name of the language after them if you like.

````markdown
```html
<p>Hello</p>
```
````

The result:

```html
<p>Hello</p>
```

If the code itself contains backticks, use one more around it. Keep the lines in a code block short, because the browser does not wrap them without styling.

## Quotes

Start each line of a quote with a greater-than sign. The rest of Markdown works inside a quote too.

```markdown
> Write for the reader.
>
> - Be brief
> - Be clear
```

The result:

> Write for the reader.
>
> - Be brief
> - Be clear

## Horizontal rules

Three hyphens on a line of their own make a horizontal rule. Leave a blank line above it, or the text above becomes a heading.

```markdown
First topic.

---

Second topic.
```

The result:

First topic.

---

Second topic.

## Showing punctuation literally

Put a backslash before a character that would otherwise count as formatting.

```markdown
\*Not emphasis\*
\# Not a heading
```

The result:

\*Not emphasis\*
\# Not a heading

## HTML in Markdown

Markdown also allows HTML in the text, but Hugo leaves it out by default. This theme keeps that setting, so the structure of every page stays predictable.
