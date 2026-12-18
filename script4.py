import math
import os
import sys
import threading
import time
import numpy as np
import sounddevice as sd

# autor: Douglas Magalhães

SAMPLE_RATE = 44100
AMPLITUDE = 0.15

# Códigos de cor ANSI para terminal Linux
AMARELO = "\033[1;33m"
CINZA = "\033[1;37m"
CIANO = "\033[0;36m"
RESET = "\033[0m"

# Silhueta de um Batarangue
BATARANG = [
    "          /\\                                           /\\          ",
    "         /  \\                 /\\   /\\                 /  \\         ",
    "        / /\\ \\               /  \\_/  \\               / /\\ \\        ",
    "       / /  \\ \\_____________/         \\_____________/ /  \\ \\       ",
    "      / /    \\_______________________________________/    \\ \\      ",
    "     / /             ___---'''       '''---___             \\ \\     ",
    "    / /         _--''                         ''--_         \\ \\    ",
    "   / /      _.-'           _.--'''''--._           '-._      \\ \\   ",
    "  / /    .-'           _.-'             '-._           '-.    \\ \\  ",
    " /_/  .-'          _.-'                     '-._          '-.  \\_\\ ",
    "     '         _.-'                             '-._         '     ",
    "              '                                     '              ",
]


def criar_trecho_varredura(f_inicial: float, f_final: float, duracao: float) -> np.ndarray:
    n_amostras = int(SAMPLE_RATE * duracao)
    freqs = np.linspace(f_inicial, f_final, n_amostras)
    fase = 2.0 * np.pi * np.cumsum(freqs) / SAMPLE_RATE
    onda = AMPLITUDE * np.sin(fase)

    fade_len = min(int(SAMPLE_RATE * 0.015), n_amostras // 4)
    if fade_len > 0:
        onda[:fade_len] *= np.linspace(0.0, 1.0, fade_len)
        onda[-fade_len:] *= np.linspace(1.0, 0.0, fade_len)

    return onda.astype(np.float32)


def espelhar_caracteres(texto: str) -> str:
    """Inverte barras e parênteses para que o desenho faça sentido quando visto de costas."""
    mapa = str.maketrans({"/": "\\", "\\": "/", "(": ")", ")": "(", "<": ">", ">": "<"})
    return texto[::-1].translate(mapa)


def renderizar_batarang(angulo: float) -> str:
    """Simula rotação 3D horizontal do Batarangue no topo do terminal."""
    escala_x = math.cos(angulo)
    largura_orig = max(len(linha) for linha in BATARANG)
    largura_atual = max(2, int(round(largura_orig * abs(escala_x))))
    espaco_esq = " " * ((largura_orig - largura_atual) // 2 + 2)

    # Alterna entre frente (amarelo) e verso metálico (cinza) durante o giro
    cor_atual = AMARELO if escala_x >= 0 else CINZA

    linhas_frame = []
    for linha in BATARANG:
        linha_pad = linha.ljust(largura_orig)
        if escala_x < 0:
            linha_pad = espelhar_caracteres(linha_pad)

        nova_linha = "".join(
            linha_pad[min(largura_orig - 1, int(i * largura_orig / largura_atual))]
            for i in range(largura_atual)
        )
        # Limpa até o fim da linha (\033[K) para não deixar rastros ao encolher no giro
        linhas_frame.append(f"{espaco_esq}{cor_atual}{nova_linha}{RESET}\033[K")

    cabecalho = f"{CIANO}=== BATARANGUE EMISSOR | LOOP 12 kHz <-> 18 kHz ==={RESET}\033[K"
    rodape = "Pressione Ctrl+C para encerrar.\033[K"
    return "\n".join([cabecalho, "\033[K", *linhas_frame, "\033[K", rodape])


def tocar_audio_loop(parar_evento: threading.Event, padrao_loop: np.ndarray) -> None:
    idx = 0
    total = len(padrao_loop)

    def callback(outdata, frames, time_info, status):
        nonlocal idx
        if parar_evento.is_set():
            outdata.fill(0)
            raise sd.CallbackStop()

        restante = frames
        pos_saida = 0
        while restante > 0:
            disponivel = total - idx
            bloco = min(restante, disponivel)
            outdata[pos_saida : pos_saida + bloco, 0] = padrao_loop[idx : idx + bloco]
            idx = (idx + bloco) % total
            pos_saida += bloco
            restante -= bloco

    with sd.OutputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        blocksize=1024,
        callback=callback,
    ):
        while not parar_evento.is_set():
            time.sleep(0.05)


def main() -> None:
    subida = criar_trecho_varredura(12000.0, 18000.0, 0.4)
    pausa = np.zeros(int(SAMPLE_RATE * 0.15), dtype=np.float32)
    descida = criar_trecho_varredura(18000.0, 12000.0, 0.4)
    padrao_loop = np.concatenate([subida, pausa, descida, pausa])

    parar_evento = threading.Event()
    thread_audio = threading.Thread(
        target=tocar_audio_loop,
        args=(parar_evento, padrao_loop),
        daemon=True,
    )
    thread_audio.start()

    os.system("cls" if os.name == "nt" else "clear")
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    angulo = 0.0
    try:
        while True:
            sys.stdout.write("\033[H" + renderizar_batarang(angulo) + "\n")
            sys.stdout.flush()
            angulo += 0.16
            time.sleep(0.04)
    except KeyboardInterrupt:
        parar_evento.set()
        thread_audio.join(timeout=1.0)
    finally:
        sys.stdout.write("\033[?25h\nEncerrado.\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
