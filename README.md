# YouTube Media Downloader Pro

Aplicação desktop desenvolvida em **Python** e **Tkinter** para baixar vídeos do YouTube em diferentes formatos ou extrair áudio diretamente em **MP3**, com escolha personalizada do diretório de destino e feedback de progresso em tempo real sem travar a interface.

## Funcionalidades

* **Download de Vídeo com Escolha de Formato:** Baixa o melhor fluxo de vídeo e áudio disponível e mescla nos formatos **MP4**, **MKV** ou **WebM**.
* **Conversão Direta para MP3:** Extrai o áudio e converte automaticamente para **MP3 (192 kbps)** via `FFmpeg`.
* **Seleção de Pasta de Destino:** Permite escolher onde salvar os arquivos (com padrão na pasta `Downloads` do usuário).
* **Interface Não Bloqueante:** Utiliza `threading` e `root.after` para manter a janela responsiva durante o download e o processamento.
* **Progresso em Tempo Real:** Exibe porcentagem concluída, velocidade de download e tempo estimado restante (ETA).
* **Prevenção de Playlists Acidentais:** Configurado com `noplaylist: True` para baixar apenas o vídeo informado.

## Pré-requisitos

1. **Python 3.9+**
2. **FFmpeg** instalado e adicionado ao `PATH` do sistema:
   * **Windows:** `winget install Gyan.FFmpeg`
   * **Linux (Ubuntu/Debian):** `sudo apt update && sudo apt install ffmpeg`
   * **macOS:** `brew install ffmpeg`

## Instalação

```bash
git clone [https://github.com/nata27junior/ferramenta_download_video_youtube_mp3.git)
cd youtube-media-downloader-pro
pip install yt-dlp
```

## Como Usar

```bash
python youtube_downloader.py
```

1. Cole o link do vídeo do YouTube no campo de URL (ou clique em **Colar**).
2. Escolha a pasta onde deseja salvar o arquivo em **Procurar...**.
3. Selecione **Baixar Vídeo** (e o formato desejado) ou **Converter direto para Áudio (MP3 - 192kbps)**.
4. Clique em **INICIAR DOWNLOAD** e acompanhe o progresso.

## Aviso Legal

Este projeto foi criado com fins educacionais e de uso pessoal. Respeite os Termos de Serviço do YouTube e os direitos autorais dos criadores de conteúdo ao baixar qualquer mídia.# ferramenta_download_video_youtube_mp3
