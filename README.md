# Football Analysis System

An AI-powered football match analysis pipeline using YOLOv8 and ByteTrack.

## Features
- Player, referee and ball detection using YOLOv8
- Multi-object tracking with persistent IDs via ByteTrack
- Team assignment using KMeans color clustering
- Ball possession tracking with live % overlay

## Setup

### 1. Clone the repo
git clone https://github.com/himanshu0989/football-analysis.git
cd football-analysis

### 2. Install dependencies
pip install -r requirements.txt

### 3. Add your files (not included due to size)
- Place YOLOv8 weights at models/best.pt
- Place input video at input_videos/sample_match.mp4

### 4. Run
python main.py

## Output
- Annotated video saved to output/output_video.mp4

## Project Structure
- trackers/              — detection + tracking pipeline
- team_assigner/         — KMeans team color clustering
- player_ball_assigner/  — ball possession logic
- utils/                 — bbox and video helper functions