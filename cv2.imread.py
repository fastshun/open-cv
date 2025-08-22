#Python版のOpenCVでは、cv2.imread()関数で画像を読み込むことができます。

import cv2
import numpy as np

#画像の読み込みRGB(img=NumPy配列（読み込んだ画像の画素値を格納）)
img = cv2.imread(r"C:/Users/SHUN/Documents/GitHub/puroguraminguouyou/open-cv/ex0.png", cv2.IMREAD_COLOR)

#画像の読み込みグレースケール
gray = cv2.imread(r"C:/Users/SHUN/Documents/GitHub/puroguraminguouyou/open-cv/ex0.png", cv2.IMREAD_GRAYSCALE)

#画像の読み込みRGBA
rgba = cv2.imread(r"C:/Users/SHUN/Documents/GitHub/puroguraminguouyou/open-cv/ex0.png", cv2.IMREAD_UNCHANGED)



#画素値の表示
if img is None or gray is None or rgba is None:
    print("画像の読み込みに失敗しました。パスを確認してください。")
else:
    print("rgb=\n", img)
    print("\n--------------\n")
    print("gray=\n", gray)
    print("\n--------------\n")
    print("rgba=\n", rgba)
    
#31がいっぱいでるのは使用した画像のスケールが大きすぎるため最初の色であるグレーしかターミナル上で表示させることができなかったためである