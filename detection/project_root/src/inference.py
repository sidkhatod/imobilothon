import cv2, torch
import matplotlib.pyplot as plt

def preprocess_image(img_path, size=640):
    img = cv2.imread(img_path)
    img = cv2.resize(img, (size, size))
    img_t = torch.from_numpy(img).permute(2,0,1).float().unsqueeze(0)/255.0
    return img_t, img

def visualize_results(img, results):
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    title = ", ".join([f"{k}: {v['score']:.2f}" for k,v in results.items()])
    plt.title(f"Hazards → {title}")
    plt.axis('off')
    plt.show()
