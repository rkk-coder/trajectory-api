# Trajectory Prediction API

## Description
API for predicting vehicle trajectories and detecting possible collisions.

## Features
- Predict future positions of vehicles
- Collision detection
- Simple physics-based model

## Technologies
- Python
- FastAPI

## Installation
pip install -r requirements.txt

## Run
uvicorn main:app --reload

## Usage

POST /predict/

Example request:
[
  {"id": 1, "x": 0, "y": 0, "vx": 2, "vy": 1},
  {"id": 2, "x": 5, "y": 2, "vx": -1, "vy": 0}
]
