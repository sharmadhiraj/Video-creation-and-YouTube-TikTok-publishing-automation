"""MoviePy 2.x: crop footage to 9:16, loop it if too short, add quiet music, burn in the overlay."""
import random

from moviepy import AudioFileClip, CompositeVideoClip, ImageClip, VideoFileClip, afx, concatenate_videoclips, vfx

W, H = 1080, 1920


def duration_for(text):
    return max(8, min(len(text.split()) // 2, 20))  # reading speed: ~2 words per second, clamped to 8-20 s


def background(path, seconds):
    clip = VideoFileClip(path)
    clip = clip.subclipped(0, clip.duration - 0.1)  # the last frame is often broken
    clip = vfx.Resize(height=H).apply(clip)
    clip = vfx.Crop(x_center=clip.w / 2, y_center=clip.h / 2, width=W, height=H).apply(clip)

    if clip.duration < seconds:  # loop with a short crossfade so the seam is invisible
        n = int(seconds // (clip.duration - 0.5)) + 1
        parts = [clip] + [vfx.CrossFadeIn(0.5).apply(clip) for _ in range(n - 1)]
        return concatenate_videoclips(parts, padding=-0.5, method="compose").subclipped(0, seconds)

    start = random.uniform(0, clip.duration - seconds)  # random slice keeps repeats varied
    return clip.subclipped(start, start + seconds)


def music(path, seconds):
    audio = AudioFileClip(path)
    if audio.duration < seconds:
        audio = audio.with_effects([afx.AudioFadeIn(1), afx.AudioFadeOut(1)]).with_effects([afx.AudioLoop(duration=seconds)])
    else:
        start = random.uniform(0, audio.duration - seconds)
        audio = audio.subclipped(start, start + seconds).with_effects([afx.AudioFadeOut(2)])
    return audio.with_volume_scaled(0.16)  # keep music well below any voice or text focus


def build(video, audio, overlay_png, text, out="final.mp4"):
    seconds = duration_for(text)
    overlay = ImageClip(overlay_png).with_duration(seconds).with_position("center")
    final = CompositeVideoClip([background(video, seconds), overlay])
    final.audio = music(audio, seconds)
    final.write_videofile(
        out, fps=30, codec="libx264", audio_codec="aac", preset="slow", threads=4, logger=None,
        ffmpeg_params=["-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
