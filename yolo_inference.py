from ultralytics import YOLO

model = YOLO('models/best.pt')

results = model.predict(r'C:\Football_project\input_videos\08fd33_4.mp4' , save = True)

print("model loaded successfully!")

print(results[0])

print('#####################################33')

for box in results[0].boxes:
    print(box)