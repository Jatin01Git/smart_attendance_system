import cv2
import os

# Get current project folder path
BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

# Dataset path
DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "student_images"
)


def capture_faces():

    student_id = input(
        "Enter Student ID: "
    ).strip()

    student_name = input(
        "Enter Student Name: "
    ).strip()

    folder_name = (
        f"{student_id}_{student_name}"
    )

    student_folder = os.path.join(
        DATASET_PATH,
        folder_name
    )

    # Check if student exists
    if not os.path.exists(
        student_folder
    ):
        print(
            "Student folder not found!"
        )
        return

    # Open webcam
    camera = cv2.VideoCapture(0)

    image_count = 0

    print(
        "\nPress 'q' to quit"
    )

    while True:

        success, frame = (
            camera.read()
        )

        if not success:
            print(
                "Camera Error"
            )
            break

        # Show camera
        cv2.imshow(
            "Capture Faces",
            frame
        )

        # Save image
        image_path = os.path.join(
            student_folder,
            f"{folder_name}_{image_count}.jpg"
        )

        cv2.imwrite(
            image_path,
            frame
        )

        image_count += 1

        # Stop at 50 images
        if image_count >= 50:
            break

        # Quit button
        if (
            cv2.waitKey(1)
            & 0xFF
            == ord('q')
        ):
            break

    camera.release()
    cv2.destroyAllWindows()

    print(
        f"\n{image_count} images captured!"
    )


# Run Program
if __name__ == "__main__":
    capture_faces()