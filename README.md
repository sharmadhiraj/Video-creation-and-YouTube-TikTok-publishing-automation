# Video creation and YouTube/TikTok publishing automation

**Status:** Operational / Private Source

A fully automated system to **create, compose, and publish short videos** to YouTube Shorts and TikTok. Designed as a pilot project to explore end-to-end content automation pipelines using Python, Selenium, and lightweight VPS workflows.  

<img width="1536" height="1024" alt="header" src="https://github.com/user-attachments/assets/336579b2-89b1-45c6-baeb-9777793a812b" />


## Overview

This project demonstrates **complete automation from content collection to video publishing**, handling every step programmatically. It shows practical expertise in Python development, browser automation, video/audio processing, and production-ready pipeline design.

## Key Features

* **Content Collection:** Scrapes and organizes textual or structured content for video overlays.
* **Video & Audio Composition:** Combines images, text overlays, royalty-free videos, and background music into vertical video clips (1080×1920).
  
* **Dynamic Video Rendering:** Uses Python libraries like **MoviePy** and **PIL** for:

  * Resizing and cropping background videos
  * Text wrapping and dynamic font scaling
  * Overlaying multi-line text and subtitles
  * Looping, fading, and trimming audio tracks
    
* **Automated Publishing:**

  * Uploads to **YouTube Shorts** and **TikTok** using **Selenium** with Chrome debugger
  * Handles login workflows, page navigation, and video submission automatically
  * Logs activity and records sessions for debugging
    
* **VPS-Friendly Execution:** Runs headlessly on Linux VPS using **PyVirtualDisplay**, enabling fully automated 24/7 operation.
* **Job Scheduling:** Automatically generates and uploads videos every 4–6 hours.
* **Logging & Monitoring:** Captures errors, logs execution steps, and sends recordings/screenshots for review.

## Workflow Summary

1. **Collect Content** – Scrapes quotes, text, or structured data for overlay.
2. **Generate Overlay** – Calculates font sizes, wraps text, and renders images using PIL.
3. **Prepare Media** – Crops background videos, trims audio, ensures duration alignment.
4. **Compose Video** – Combines background, overlay, and audio using MoviePy.
5. **Publish Automatically** – Uses Selenium attached to Chrome debugger to upload to YouTube and TikTok.
6. **Monitor & Record** – Logs steps and records sessions for debugging or audit.

## Technology Stack

* **Python 3.11+** – Core scripting and automation
* **MoviePy & PIL** – Video & image processing
* **Selenium + Chrome Debugger** – Browser automation & publishing
* **PyVirtualDisplay / xvfb** – Headless display on Linux VPS
* **FFmpeg** – Video/audio encoding and compositing
* **Linux VPS (Contabo / similar)** – Lightweight, cost-effective execution environment

## Project Highlights

* End-to-end **autonomous video pipeline** for multiple platforms
* Handles dynamic content, media compositing, and automated publishing
* **Fully autonomous:** generates and uploads videos without manual intervention
* Optimized for **lightweight compute** and **reliable scheduling**

## Channels

* **YouTube:** [Hourly Motivation Bits](https://www.youtube.com/@HourlyMotivationBits/shorts)
* **TikTok:** [Hourly Motivation Bits](https://www.tiktok.com/@hourlymotivationbits)

## Next Steps

* Integrate AI-generated content for overlays
* Implement smarter scheduling and analytics for content performance

<hr>

Though I’m a mobile app developer by profession, I love exploring different languages and stacks, especially automation tools and extensions. Feel free to [connect](https://www.linkedin.com/in/dhiraj-sharma-84b7ba138/) for feedback or discussion.

