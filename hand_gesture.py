import cv2
import mediapipe as mp
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


# ==========================================================
# GLOBAL GESTURE
# ==========================================================

latest_gesture = 0

gesture_lock = threading.Lock()


# ==========================================================
# HTTP SERVER
# ==========================================================

class GestureHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/gesture":

            with gesture_lock:
                gesture = latest_gesture

            response = str(gesture).encode("utf-8")

            self.send_response(200)

            self.send_header(
                "Content-Type",
                "text/plain"
            )

            self.send_header(
                "Content-Length",
                str(len(response))
            )

            self.end_headers()

            self.wfile.write(response)

        else:

            self.send_response(404)

            self.end_headers()

    def log_message(self, format, *args):
        pass


# ==========================================================
# START HTTP SERVER
# ==========================================================

def start_server():

    server = ThreadingHTTPServer(
        ("0.0.0.0", 5000),
        GestureHandler
    )

    print("[OK] Gesture server running")
    print("[OK] Port: 5000")

    server.serve_forever()


# ==========================================================
# COUNT FINGERS
# ==========================================================

def count_fingers(landmarks):

    fingers = 0

    # Index
    if landmarks[8].y < landmarks[6].y:
        fingers += 1

    # Middle
    if landmarks[12].y < landmarks[10].y:
        fingers += 1

    # Ring
    if landmarks[16].y < landmarks[14].y:
        fingers += 1

    # Pinky
    if landmarks[20].y < landmarks[18].y:
        fingers += 1

    # Thumb
    if landmarks[4].x < landmarks[3].x:
        fingers += 1

    return max(0, min(5, fingers))


# ==========================================================
# MAIN
# ==========================================================

def main():

    global latest_gesture

    # Start HTTP server
    server_thread = threading.Thread(
        target=start_server,
        daemon=True
    )

    server_thread.start()


    # ======================================================
    # CAMERA
    # ======================================================

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():

        print("[ERROR] Could not open webcam.")

        return


    # ======================================================
    # MEDIAPIPE
    # ======================================================

    BaseOptions = mp.tasks.BaseOptions

    HandLandmarkerOptions = (
        mp.tasks.vision.HandLandmarkerOptions
    )

    HandLandmarker = (
        mp.tasks.vision.HandLandmarker
    )

    RunningMode = (
        mp.tasks.vision.RunningMode
    )


    options = HandLandmarkerOptions(

        base_options=BaseOptions(
            model_asset_path="hand_landmarker.task"
        ),

        running_mode=RunningMode.VIDEO,

        num_hands=1,

        min_hand_detection_confidence=0.5,

        min_hand_presence_confidence=0.5,

        min_tracking_confidence=0.5
    )


    # ======================================================
    # HAND TRACKER
    # ======================================================

    with HandLandmarker.create_from_options(options) as landmarker:

        timestamp = 0

        last_gesture = -1

        while True:

            success, frame = camera.read()

            if not success:
                break


            # Mirror webcam

            frame = cv2.flip(frame, 1)


            # Convert BGR → RGB

            rgb = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )


            image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb
            )


            timestamp += 33


            result = landmarker.detect_for_video(
                image,
                timestamp
            )


            gesture_text = "NO HAND"


            # ==================================================
            # HAND DETECTED
            # ==================================================

            if result.hand_landmarks:

                landmarks = result.hand_landmarks[0]

                fingers = count_fingers(
                    landmarks
                )

                gesture_text = (
                    f"{fingers} FINGER(S)"
                )


                # Update server value

                with gesture_lock:

                    latest_gesture = fingers


                # Draw landmarks

                for point in landmarks:

                    x = int(
                        point.x *
                        frame.shape[1]
                    )

                    y = int(
                        point.y *
                        frame.shape[0]
                    )

                    cv2.circle(
                        frame,
                        (x, y),
                        5,
                        (0, 255, 0),
                        -1
                    )


                if fingers != last_gesture:

                    print(
                        f"[GESTURE] {fingers}"
                    )

                    last_gesture = fingers


            else:

                gesture_text = "NO HAND"


                with gesture_lock:

                    latest_gesture = 0


                if last_gesture != 0:

                    print("[GESTURE] 0")

                    last_gesture = 0


            # ==================================================
            # DISPLAY
            # ==================================================

            cv2.rectangle(
                frame,
                (10, 10),
                (380, 75),
                (20, 20, 20),
                -1
            )


            cv2.putText(
                frame,
                gesture_text,
                (25, 55),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (255, 255, 255),
                2
            )


            cv2.imshow(
                "Hand Gesture -> Wokwi LEDs",
                frame
            )


            if cv2.waitKey(1) & 0xFF == ord("q"):
                break


    camera.release()

    cv2.destroyAllWindows()


# ==========================================================
# START
# ==========================================================

if __name__ == "__main__":
    main()