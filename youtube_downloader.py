import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import yt_dlp


class YouTubeDownloaderApp:

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("YouTube Media Downloader Pro")
        self.root.geometry("700x450")
        self.root.resizable(False, False)

        # Configuração de estilo moderno
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Variáveis de controle da interface
        self.url_var = tk.StringVar()
        self.save_path_var = tk.StringVar(
            value=os.path.join(os.path.expanduser("~"), "Downloads")
        )
        self.mode_var = tk.StringVar(value="video")
        self.format_var = tk.StringVar(value="mp4")
        self.status_var = tk.StringVar(
            value="Pronto para iniciar. Cole o link acima."
        )
        self.progress_var = tk.DoubleVar(value=0.0)

        self.is_downloading = False
        self._build_ui()

    def _build_ui(self):
        """Constrói todos os elementos visuais da interface."""
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Seção 1: URL do Vídeo ---
        ttk.Label(
            main_frame,
            text="Link do Vídeo do YouTube:",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor=tk.W)

        url_frame = ttk.Frame(main_frame)
        url_frame.pack(fill=tk.X, pady=(5, 15))

        self.url_entry = ttk.Entry(
            url_frame, textvariable=self.url_var, font=("Segoe UI", 10)
        )
        self.url_entry.pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5), ipady=3
        )

        btn_paste = ttk.Button(
            url_frame, text="Colar", width=8, command=self._paste_url
        )
        btn_paste.pack(side=tk.RIGHT, ipady=2)

        # --- Seção 2: Diretório de Destino ---
        ttk.Label(
            main_frame,
            text="Salvar arquivo em:",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor=tk.W)

        path_frame = ttk.Frame(main_frame)
        path_frame.pack(fill=tk.X, pady=(5, 15))

        self.path_entry = ttk.Entry(
            path_frame,
            textvariable=self.save_path_var,
            font=("Segoe UI", 9),
            state="readonly",
        )
        self.path_entry.pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5), ipady=3
        )

        btn_browse = ttk.Button(
            path_frame, text="Procurar...", command=self._browse_folder
        )
        btn_browse.pack(side=tk.RIGHT, ipady=2)

        # --- Seção 3: Opções de Download e Formato ---
        options_frame = ttk.LabelFrame(
            main_frame, text="Configurações de Saída", padding="12"
        )
        options_frame.pack(fill=tk.X, pady=(0, 15))

        # Radio Buttons (Vídeo vs Áudio MP3)
        rb_video = ttk.Radiobutton(
            options_frame,
            text="Baixar Vídeo",
            variable=self.mode_var,
            value="video",
            command=self._toggle_format_combo,
        )
        rb_video.grid(row=0, column=0, sticky=tk.W, padx=(0, 20))

        rb_audio = ttk.Radiobutton(
            options_frame,
            text="Converter direto para Áudio (MP3 - 192kbps)",
            variable=self.mode_var,
            value="audio",
            command=self._toggle_format_combo,
        )
        rb_audio.grid(row=0, column=1, sticky=tk.W)

        # Seletor de extensão de vídeo
        ttk.Label(options_frame, text="Formato do Vídeo:").grid(
            row=1, column=0, sticky=tk.W, pady=(12, 0)
        )

        self.format_combo = ttk.Combobox(
            options_frame,
            textvariable=self.format_var,
            values=["mp4", "mkv", "webm"],
            state="readonly",
            width=12,
        )
        self.format_combo.grid(row=1, column=1, sticky=tk.W, pady=(12, 0))

        # --- Seção 4: Progresso e Ação ---
        self.progress_bar = ttk.Progressbar(
            main_frame,
            variable=self.progress_var,
            maximum=100,
            mode="determinate",
        )
        self.progress_bar.pack(fill=tk.X, pady=(5, 5))

        self.status_label = ttk.Label(
            main_frame,
            textvariable=self.status_var,
            font=("Segoe UI", 9, "italic"),
            foreground="#444",
        )
        self.status_label.pack(anchor=tk.W, pady=(0, 15))

        self.download_btn = ttk.Button(
            main_frame, text="INICIAR DOWNLOAD", command=self._start_download
        )
        self.download_btn.pack(fill=tk.X, ipady=6)

    def _paste_url(self):
        """Cola o conteúdo da área de transferência no campo de URL."""
        try:
            clipboard_text = self.root.clipboard_get()
            self.url_var.set(clipboard_text.strip())
        except tk.TclError:
            pass

    def _browse_folder(self):
        """Abre a janela nativa do sistema para seleção de pasta."""
        folder = filedialog.askdirectory(initialdir=self.save_path_var.get())
        if folder:
            self.save_path_var.set(folder)

    def _toggle_format_combo(self):
        """Habilita ou desabilita a escolha de formato de vídeo conforme o modo."""
        if self.mode_var.get() == "audio":
            self.format_combo.configure(state="disabled")
        else:
            self.format_combo.configure(state="readonly")

    def _progress_hook(self, d: dict):
        """Callback chamado pelo yt-dlp a cada pacote baixado."""
        if d["status"] == "downloading":
            total_bytes = d.get("total_bytes") or d.get("total_bytes_estimate")
            downloaded = d.get("downloaded_bytes", 0)

            if total_bytes:
                percent = (downloaded / total_bytes) * 100
                speed = d.get("_speed_str", "N/A").strip()
                eta = d.get("_eta_str", "N/A").strip()

                # Atualiza a UI de forma thread-safe usando root.after
                self.root.after(0, self.progress_var.set, percent)
                self.root.after(
                    0,
                    self.status_var.set,
                    f"Baixando: {percent:.1f}% | Velocidade: {speed} | Restante: {eta}",
                )

        elif d["status"] == "finished":
            self.root.after(0, self.progress_var.set, 100.0)
            self.root.after(
                0,
                self.status_var.set,
                "Download concluído! Processando/Convertendo mídia (FFmpeg)...",
            )

    def _start_download(self):
        """Valida os campos e dispara a thread de download."""
        if self.is_downloading:
            return

        url = self.url_var.get().strip()
        save_dir = self.save_path_var.get().strip()

        if not url:
            messagebox.showwarning(
                "Aviso", "Por favor, insira um link válido do YouTube."
            )
            return

        if not os.path.isdir(save_dir):
            messagebox.showerror(
                "Erro", "O diretório selecionado não é válido."
            )
            return

        # Prepara estado da interface
        self.is_downloading = True
        self.download_btn.configure(state="disabled")
        self.progress_var.set(0)
        self.status_var.set("Obtendo informações do vídeo...")

        # Inicia o worker em segundo plano
        thread = threading.Thread(
            target=self._download_worker, args=(url, save_dir), daemon=True
        )
        thread.start()

    def _download_worker(self, url: str, save_dir: str):
        """Executa o download isolado da thread principal da interface gráfica."""
        mode = self.mode_var.get()
        video_ext = self.format_var.get()
        output_template = os.path.join(save_dir, "%(title)s.%(ext)s")

        ydl_opts = {
            "outtmpl": output_template,
            "progress_hooks": [self._progress_hook],
            "noplaylist": True,  # Evita baixar playlists inteiras acidentalmente
            "quiet": True,
            "no_warnings": True,
        }

        if mode == "audio":
            ydl_opts.update({
                "format": "bestaudio/best",
                "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }],
            })
        else:
            # Baixa o melhor vídeo + melhor áudio e mescla no contêiner escolhido
            ydl_opts.update({
                "format": "bestvideo+bestaudio/best",
                "merge_output_format": video_ext,
            })

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get("title", "Arquivo")

            self.root.after(
                0,
                self._on_download_complete,
                True,
                f"Concluído: '{title}' salvo com sucesso!",
            )

        except Exception as e:
            error_msg = str(e)
            if "ffmpeg" in error_msg.lower():
                error_msg = "FFmpeg não encontrado no sistema. Instale-o para mesclar vídeo/áudio ou converter MP3."
            self.root.after(0, self._on_download_complete, False, error_msg)

    def _on_download_complete(self, success: bool, message: str):
        """Restaura a interface ao finalizar o processo (com sucesso ou erro)."""
        self.is_downloading = False
        self.download_btn.configure(state="normal")

        if success:
            self.status_var.set("Download e processamento finalizados!")
            messagebox.showinfo("Sucesso", message)
        else:
            self.progress_var.set(0)
            self.status_var.set("Falha no download.")
            messagebox.showerror("Erro no Download", f"Detalhes:\n{message}")


if __name__ == "__main__":
    root = tk.Tk()
    app = YouTubeDownloaderApp(root)
    root.mainloop()
