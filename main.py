import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2

from compression import load_image, compress_image, save_image


class WaveletCompressionApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Wavelet Image Compression Engine")
        self.root.geometry("1000x700")
        self.root.configure(bg="#eaf4f4")

        self.original = None
        self.compressed = None
        self.image_path = None

        # Heading
        title = tk.Label(
            root,
            text="Wavelet-Based Image Compression Engine",
            font=("Arial", 20, "bold"),
            bg="#eaf4f4"
        )
        title.pack(pady=15)

        # Upload Button
        tk.Button(
            root,
            text="Upload Image",
            command=self.upload_image,
            font=("Arial", 12),
            bg="#2196F3",
            fg="white"
        ).pack(pady=10)

        # Threshold
        tk.Label(
            root,
            text="Compression Threshold",
            font=("Arial", 12),
            bg="#eaf4f4"
        ).pack()

        self.threshold = tk.Scale(
            root,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=300,
            bg="#eaf4f4"
        )
        self.threshold.set(20)
        self.threshold.pack()

        # Compress Button
        tk.Button(
            root,
            text="Compress Image",
            command=self.compress,
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white"
        ).pack(pady=10)

        # Image Display
        self.image_frame = tk.Frame(root, bg="#eaf4f4")
        self.image_frame.pack(pady=15)

        self.original_label = tk.Label(
            self.image_frame,
            text="Original Image",
            bg="#eaf4f4"
        )
        self.original_label.grid(row=0, column=0, padx=20)

        self.compressed_label = tk.Label(
            self.image_frame,
            text="Compressed Image",
            bg="#eaf4f4"
        )
        self.compressed_label.grid(row=0, column=1, padx=20)

        # Results
        self.result_label = tk.Label(
            root,
            text="PSNR: --     Compression Ratio: --",
            font=("Arial", 13, "bold"),
            bg="#eaf4f4"
        )
        self.result_label.pack(pady=15)

        # Save Button
        tk.Button(
            root,
            text="Save Compressed Image",
            command=self.save_compressed,
            font=("Arial", 12),
            bg="#FF9800",
            fg="white"
        ).pack(pady=10)

    # Upload Image
    def upload_image(self):

        self.image_path = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png")
            ]
        )

        if not self.image_path:
            return

        try:
            self.original = load_image(self.image_path)

            self.show_image(
                self.original,
                self.original_label,
                "Original Image"
            )

            self.compressed = None

            self.compressed_label.config(
                image="",
                text="Compressed Image"
            )

            self.result_label.config(
                text="PSNR: --     Compression Ratio: --"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Display Image
    def show_image(self, image, label, title):

        display = Image.fromarray(image)
        display.thumbnail((400, 300))

        photo = ImageTk.PhotoImage(display)

        label.config(image=photo, text=title)
        label.image = photo

    # Compress Image
    def compress(self):

        if self.original is None:
            messagebox.showwarning(
                "Warning",
                "Please upload an image first!"
            )
            return

        threshold = self.threshold.get()

        self.compressed, psnr, ratio = compress_image(
            self.original,
            threshold
        )

        self.show_image(
            self.compressed,
            self.compressed_label,
            "Compressed Image"
        )

        self.result_label.config(
            text=f"PSNR: {psnr:.2f} dB    "
                 f"Coefficient Ratio: {ratio:.2f}:1"
        )

    # Save Image
    def save_compressed(self):

        if self.compressed is None:
            messagebox.showwarning(
                "Warning",
                "Please compress an image first!"
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg")
            ]
        )

        if path:
            try:
                cv2.imwrite(path, self.compressed)
                messagebox.showinfo(
                    "Success",
                    "Compressed image saved successfully!"
                )
            except Exception as e:
                messagebox.showerror("Error", str(e))


# Run Application
if __name__ == "__main__":

    root = tk.Tk()

    app = WaveletCompressionApp(root)

    root.mainloop()
