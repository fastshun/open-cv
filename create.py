import cv2

img_path = r"C:/Users/SHUN/Documents/GitHub/puroguraminguouyou/open-cv/ex0.png"
img = cv2.imread(img_path, cv2.IMREAD_COLOR)

if img is None:
    print("画像読み込み失敗")
else:
    print("画像サイズ:", img.shape)       # 高さ、幅、チャンネル数
    print("画素の最小値:", img.min())    # 最小の画素値
    print("画素の最大値:", img.max())    # 最大の画素値
