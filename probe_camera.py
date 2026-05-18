"""
RootHealthScanner — Soil Probe Camera Interface
Handles image acquisition from USB or CSI camera modules
mounted on soil probe rigs.
"""

import cv2
import time
import threading
import queue
from dataclasses import dataclass, field
from typing import Optional, Callable
from loguru import logger


@dataclass
class ProbeFrame:
    """A single captured frame from the soil probe camera."""
    image_bytes: bytes
    timestamp: float = field(default_factory=time.time)
    depth_cm: Optional[float] = None
    location_label: Optional[str] = None


class ProbeCamera:
    """
    Manages the soil probe camera lifecycle:
    - Single frame capture
    - Continuous acquisition loop with frame queue
    - Auto-reconnect on disconnect
    """

    def __init__(self, camera_index: int = 0, resolution: tuple = (1280, 720)):
        self.camera_index = camera_index
        self.resolution = resolution
        self._cap: Optional[cv2.VideoCapture] = None
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._frame_queue: queue.Queue = queue.Queue(maxsize=10)
        self._on_frame_callbacks: list[Callable[[ProbeFrame], None]] = []

    def connect(self) -> bool:
        """Open the camera device."""
        self._cap = cv2.VideoCapture(self.camera_index)
        if not self._cap.isOpened():
            logger.error(f"Failed to open camera at index {self.camera_index}.")
            return False

        self._cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution[0])
        self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution[1])
        self._cap.set(cv2.CAP_PROP_AUTOFOCUS, 1)

        actual_w = int(self._cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_h = int(self._cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        logger.info(f"Camera connected at index {self.camera_index} — {actual_w}x{actual_h}")
        return True

    def disconnect(self):
        """Release the camera device."""
        self.stop_acquisition()
        if self._cap and self._cap.isOpened():
            self._cap.release()
            logger.info("Camera disconnected.")

    def capture_frame(self, depth_cm: Optional[float] = None, location_label: Optional[str] = None) -> ProbeFrame:
        """Capture a single frame synchronously."""
        if self._cap is None or not self._cap.isOpened():
            raise RuntimeError("Camera is not connected. Call connect() first.")

        ret, frame = self._cap.read()
        if not ret:
            raise RuntimeError("Failed to read frame from camera.")

        success, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
        if not success:
            raise RuntimeError("Failed to encode frame as JPEG.")

        return ProbeFrame(
            image_bytes=buffer.tobytes(),
            depth_cm=depth_cm,
            location_label=location_label,
        )

    def on_frame(self, callback: Callable[[ProbeFrame], None]):
        """Register a callback to receive frames during continuous acquisition."""
        self._on_frame_callbacks.append(callback)

    def start_acquisition(self, fps: int = 5):
        """Start continuous frame acquisition in a background thread."""
        if self._running:
            logger.warning("Acquisition already running.")
            return

        if self._cap is None or not self._cap.isOpened():
            raise RuntimeError("Camera is not connected.")

        self._running = True
        self._thread = threading.Thread(
            target=self._acquisition_loop,
            args=(fps,),
            daemon=True,
            name="ProbeAcquisition",
        )
        self._thread.start()
        logger.info(f"Continuous acquisition started at {fps} fps.")

    def stop_acquisition(self):
        """Stop the continuous acquisition loop."""
        self._running = False
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=3.0)
        logger.info("Acquisition stopped.")

    def get_frame(self, timeout: float = 2.0) -> Optional[ProbeFrame]:
        """Get the next frame from the acquisition queue (blocking)."""
        try:
            return self._frame_queue.get(timeout=timeout)
        except queue.Empty:
            return None

    def _acquisition_loop(self, fps: int):
        interval = 1.0 / fps
        while self._running:
            start = time.monotonic()
            try:
                frame = self.capture_frame()
                # Push to queue (drop oldest if full)
                if self._frame_queue.full():
                    try:
                        self._frame_queue.get_nowait()
                    except queue.Empty:
                        pass
                self._frame_queue.put_nowait(frame)

                for cb in self._on_frame_callbacks:
                    try:
                        cb(frame)
                    except Exception as e:
                        logger.error(f"Frame callback error: {e}")

            except RuntimeError as e:
                logger.error(f"Acquisition error: {e}. Attempting reconnect...")
                time.sleep(2.0)
                self.connect()

            elapsed = time.monotonic() - start
            sleep_time = interval - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)


def list_available_cameras(max_index: int = 5) -> list[int]:
    """Scan for available camera indices."""
    available = []
    for i in range(max_index):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            available.append(i)
            cap.release()
    return available


if __name__ == "__main__":
    # Quick hardware test
    cameras = list_available_cameras()
    print(f"Available cameras: {cameras}")

    if cameras:
        cam = ProbeCamera(camera_index=cameras[0])
        if cam.connect():
            frame = cam.capture_frame(depth_cm=15.0, location_label="test_plot_A")
            print(f"Captured frame: {len(frame.image_bytes)} bytes at depth {frame.depth_cm}cm")
            cam.disconnect()
