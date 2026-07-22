import os
import cv2 as cv
import numpy as np
import mediapipe as mp
from PIL import Image, ImageDraw, ImageFont

from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import QTimer

from multmp import Ui_Form

# 全局变量声明 
ui = None
cap = None
timer = None

# 当前模式: 
# "detect" (Haar人脸) | "face" (MP人脸检测) | "hands" (手部) 
# "wang" (网格) | "fenge" (人像分割) | "entity" (Holistic全身整体) 
# "pipe" (姿态检测) | "goods" (3D物体检测)
mode = "detect"  

# Haar 人脸检测初始化
faceCascade = cv.CascadeClassifier("./haar/haarcascade_frontalface_alt2.xml")

# MediaPipe 工具初始化
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

# 1. 人脸检测 (Face Detection - 对应 faceButton)
mp_face_detection = mp.solutions.face_detection
face_detector = None

# 2. 全身整体 (Holistic - 对应 entityButton)
mp_holistic = mp.solutions.holistic
holistic_detector = None

# 3. 手部识别 (Hands - 对应 handButton)
mp_hands = mp.solutions.hands
hands_detector = None

# 4. 人脸网格 (Face Mesh - 对应 wangButton)
mp_face_mesh = mp.solutions.face_mesh
face_mesh_detector = None

# 5. 人像分割 (Selfie Segmentation - 对应 fengeButton)
mp_selfie_segmentation = mp.solutions.selfie_segmentation
segmentation_detector = None

# 6. 姿态检测 (Pose - 对应 pipeButton)
mp_pose = mp.solutions.pose
pose_detector = None

# 7. 3D 物体检测 (Objectron - 对应 goodsButton)
mp_objectron = mp.solutions.objectron
objectron_detector = None


def render_chinese_text(img_bgr, text, position, text_color=(200, 0, 0), text_size=20):
    """辅助函数：在 OpenCV BGR 图像上绘制中文"""
    try:
        img_rgb = cv.cvtColor(img_bgr, cv.COLOR_BGR2RGB)
        pil_img = Image.fromarray(img_rgb)
        draw = ImageDraw.Draw(pil_img)
        
        font_path = "C:/Windows/Fonts/STHUPO.TTF"
        if os.path.exists(font_path):
            font = ImageFont.truetype(font_path, size=text_size, encoding="utf-8")
        else:
            font = ImageFont.load_default()
            
        draw.text(position, text, fill=text_color, font=font)
        return cv.cvtColor(np.asarray(pil_img), cv.COLOR_RGB2BGR)
    except Exception as e:
        print(f"绘制文字异常: {e}")
        return img_bgr


# --- 各功能图像处理函数 ---

def process_haar_detection(frame):
    """模式 1：纯 Haar 人脸检测 + 中文绘制"""
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    
    for (x, y, w, h) in faces:
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 0), 2)
        frame = render_chinese_text(frame, "叩丁狼", (x, y - 35), text_color=(0, 0, 200), text_size=20)
        
    return frame


def process_face_detection(frame):
    """模式 2：MediaPipe Face Detection 快速人脸检测（修正：对应 faceButton）"""
    global face_detector
    if face_detector is None:
        face_detector = mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5)
        
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = face_detector.process(image_rgb)
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    if results.detections:
        for detection in results.detections:
            mp_drawing.draw_detection(image_bgr, detection)
            
    return image_bgr


def process_entity_detection(frame):
    """模式 3：MediaPipe Holistic 全身与面部整体检测（修正：对应 entityButton）"""
    global holistic_detector
    if holistic_detector is None:
        holistic_detector = mp_holistic.Holistic(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
    
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = holistic_detector.process(image_rgb)
    image_rgb.flags.writeable = True
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    
    if results.face_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr,
            results.face_landmarks,
            mp_holistic.FACEMESH_CONTOURS,
            landmark_drawing_spec=None,
            connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_contours_style()
        )
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr,
            results.pose_landmarks,
            mp_holistic.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style()
        )
        
    return image_bgr


def process_hands_detection(frame):
    """模式 4：MediaPipe Hands 手部关键点检测"""
    global hands_detector
    if hands_detector is None:
        hands_detector = mp_hands.Hands(
            model_complexity=0,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = hands_detector.process(image_rgb)
    image_rgb.flags.writeable = True
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                image_bgr,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing_styles.get_default_hand_landmarks_style(),
                mp_drawing_styles.get_default_hand_connections_style()
            )
            
    return image_bgr


def process_mesh_detection(frame):
    """模式 5：MediaPipe Face Mesh 人脸网格检测"""
    global face_mesh_detector
    if face_mesh_detector is None:
        face_mesh_detector = mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = face_mesh_detector.process(image_rgb)
    image_rgb.flags.writeable = True
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    
    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            mp_drawing.draw_landmarks(
                image=image_bgr,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_TESSELATION,
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
            )
            mp_drawing.draw_landmarks(
                image=image_bgr,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_CONTOURS,
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_contours_style()
            )
            mp_drawing.draw_landmarks(
                image=image_bgr,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_IRISES,
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_iris_connections_style()
            )
            
    return image_bgr


def process_fenge_detection(frame):
    """模式 6：MediaPipe Selfie Segmentation 人像分割"""
    global segmentation_detector
    if segmentation_detector is None:
        segmentation_detector = mp_selfie_segmentation.SelfieSegmentation(model_selection=1)
        
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = segmentation_detector.process(image_rgb)
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    
    condition = np.stack((results.segmentation_mask,) * 3, axis=-1) > 0.1
    bg_image = np.zeros(image_bgr.shape, dtype=np.uint8)
    bg_image[:] = (192, 192, 192)  # 灰色背景
    
    output_image = np.where(condition, image_bgr, bg_image)
    return output_image


def process_pipe_detection(frame):
    """模式 7：MediaPipe Pose 人体姿态检测"""
    global pose_detector
    if pose_detector is None:
        pose_detector = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
        
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = pose_detector.process(image_rgb)
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style()
        )
        
    return image_bgr


def process_goods_detection(frame):
    """模式 8：MediaPipe Objectron 3D物体检测"""
    global objectron_detector
    if objectron_detector is None:
        objectron_detector = mp_objectron.Objectron(
            static_image_mode=False,
            max_num_objects=5,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.99,
            model_name='Shoe'
        )
        
    image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    image_rgb.flags.writeable = False
    results = objectron_detector.process(image_rgb)
    
    image_bgr = cv.cvtColor(image_rgb, cv.COLOR_RGB2BGR)
    if results.detected_objects:
        for detected_object in results.detected_objects:
            mp_drawing.draw_landmarks(image_bgr, detected_object.landmarks_2d, mp_objectron.BOX_CONNECTIONS)
            mp_drawing.draw_axis(image_bgr, detected_object.rotation, detected_object.translation)
            
    return image_bgr


# --- Qt 界面与定时器驱动 ---

def update_frame():
    """主刷帧槽函数：由 QTimer 定时触发"""
    global cap, ui, mode
    if cap is not None and cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            return
            
        # 水平镜像翻转
        frame = cv.flip(frame, 1)
        
        # 根据当前模式路由图像处理
        if mode == "detect":
            frame = process_haar_detection(frame)
        elif mode == "face":
            frame = process_face_detection(frame)
        elif mode == "entity":
            frame = process_entity_detection(frame)
        elif mode == "hands":
            frame = process_hands_detection(frame)
        elif mode == "wang":
            frame = process_mesh_detection(frame)
        elif mode == "fenge":
            frame = process_fenge_detection(frame)
        elif mode == "pipe":
            frame = process_pipe_detection(frame)
        elif mode == "goods":
            frame = process_goods_detection(frame)
            
        # 转换为 QImage 并显示在 Qt 的 cam 控件上
        height, width, channel = frame.shape
        bytes_per_line = channel * width
        q_img = QImage(frame.data, width, height, bytes_per_line, QImage.Format_BGR888)
        ui.cam.setPixmap(QPixmap.fromImage(q_img))


def check_camera():
    """辅助检查摄像头是否开启"""
    if cap is None or not cap.isOpened():
        QMessageBox.warning(None, "提示", "请先点击『打开』按钮启动摄像头！")
        return False
    return True


def on_open_click():
    """打开 / 关闭 摄像头"""
    global cap, timer, ui, mode
    mode = "detect"  # 默认开启 Haar 人脸检测模式
    
    if cap is None or not cap.isOpened():
        cap = cv.VideoCapture(0)
        if not cap.isOpened():
            QMessageBox.critical(None, "错误", "无法打开摄像头！")
            cap = None
            return
            
        timer = QTimer()
        timer.timeout.connect(update_frame)
        timer.start(30)  # 约 33 FPS
        print("摄像头已打开 (默认 Haar 检测模式)")
    else:
        if timer is not None:
            timer.stop()
        cap.release()
        cap = None
        ui.cam.clear()
        print("摄像头已关闭")


def on_face_click():
    """点击人脸按钮 -> 切换至 MediaPipe Face Detection"""
    global mode
    if check_camera():
        mode = "face"
        print("已切换至 MediaPipe 人脸检测模式")


def on_entity_click():
    """点击实体按钮 -> 切换至 MediaPipe Holistic 全身整体模式"""
    global mode
    if check_camera():
        mode = "entity"
        print("已切换至 MediaPipe 全身整体模式")


def on_hand_click():
    global mode
    if check_camera():
        mode = "hands"
        print("已切换至 MediaPipe 手部检测模式")


def on_wang_click():
    global mode
    if check_camera():
        mode = "wang"
        print("已切换至 MediaPipe Face Mesh 人脸网格模式")


def on_fenge_click():
    global mode
    if check_camera():
        mode = "fenge"
        print("已切换至 MediaPipe 人像分割模式")


def on_pipe_click():
    global mode
    if check_camera():
        mode = "pipe"
        print("已切换至 MediaPipe 姿态检测模式")


def on_goods_click():
    global mode
    if check_camera():
        mode = "goods"
        print("已切换至 MediaPipe 3D物体检测模式")


def showUi():
    global ui
    app = QApplication([])
    win = QWidget()

    ui = Ui_Form()
    ui.setupUi(win)

    # 绑定槽函数
    ui.openButton.clicked.connect(on_open_click)
    ui.faceButton.clicked.connect(on_face_click)
    ui.entityButton.clicked.connect(on_entity_click)
    ui.handButton.clicked.connect(on_hand_click)
    ui.wangButton.clicked.connect(on_wang_click)
    ui.fengeButton.clicked.connect(on_fenge_click)
    ui.pipeButton.clicked.connect(on_pipe_click)
    ui.goodsButton.clicked.connect(on_goods_click)

    win.show()
    app.exec()


if __name__ == "__main__":
    showUi()