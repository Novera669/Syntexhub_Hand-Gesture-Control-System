import cv2
import mediapipe as mp
import pyautogui
import time

# ---------------------------
# Setup MediaPipe
# ---------------------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 1  # seconds


# ---------------------------
# Finger Detection
# ---------------------------
def get_finger_states(hand_landmarks):
    states = []

    # Thumb (x-axis comparison)
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        states.append(1)
    else:
        states.append(0)

    # Other fingers (y-axis comparison)
    tips = [8, 12, 16, 20]

    for tip in tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            states.append(1)
        else:
            states.append(0)

    return states


# ---------------------------
# Gesture Classification (IMPROVED)
# ---------------------------
def classify_gesture(states):
    total_up = sum(states)

    if total_up == 0:
        return "FIST"

    elif total_up >= 4:
        return "OPEN_PALM"

    elif states[0] == 1 and states[1] == 1 and total_up <= 2:
        return "THUMBS_UP"

    return "UNKNOWN"


# ---------------------------
# Main Loop
# ---------------------------
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    gesture = "No Hand"

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

            states = get_finger_states(handLms)
            gesture = classify_gesture(states)

            # DEBUG (see what's happening)
            print("States:", states, "Gesture:", gesture)

            current_time = time.time()

            # ---------------------------
            # Action Mapping (with cooldown)
            # ---------------------------
            if current_time - last_action_time > cooldown:

                if gesture == "FIST":
                    pyautogui.press("playpause")
                    print("Action: Play/Pause")
                    last_action_time = current_time

                elif gesture == "THUMBS_UP":
                    pyautogui.press("volumeup")
                    print("Action: Volume Up")
                    last_action_time = current_time

                elif gesture == "OPEN_PALM":
                    pyautogui.press("volumedown")
                    print("Action: Volume Down")
                    last_action_time = current_time

    # Display on screen
    cv2.putText(frame, f"Gesture: {gesture}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Hand Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()