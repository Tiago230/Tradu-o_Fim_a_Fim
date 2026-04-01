# Dublagem Automática em Tempo Real (Offline)

## Descrição

Este projeto é uma **Prova de Conceito (PoC)** de um sistema capaz de realizar:

*  Captura de áudio do sistema (YouTube, Meet, etc.)
*  Transcrição automática (Speech-to-Text)
*  Tradução de inglês para português
*  Geração de voz em português (Text-to-Speech)
*  Exibição de legenda sincronizada

Tudo isso **100% offline**, sem uso de APIs pagas.

---

## Funcionalidades

* Captura de áudio via loopback (WASAPI)
* Transcrição com Whisper (faster-whisper)
* Tradução com modelos HuggingFace
* Síntese de voz com Piper
* Separação de dispositivos de áudio (evita eco)
* Legenda em tempo real
* Pipeline paralelo com filas

---

## Arquitetura

```text
Áudio do sistema
   ↓
Whisper (STT)
   ↓
Texto em inglês
   ↓
Tradução (EN → PT)
   ↓
Texto em português
   ↓
Piper (TTS)
   ↓
Áudio traduzido + legenda
```

---

## Tecnologias

* Python 3.10+
* faster-whisper
* transformers (HuggingFace)
* Piper TTS
* PyAudioWPatch (WASAPI)
* sounddevice
* Tkinter

---

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/Tiago230/Tradu-o_Fim_a_Fim.git
cd Tradu-o_Fim_a_Fim
```

---

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

### Ativar:

#### Windows (PowerShell)

```bash
.venv\Scripts\activate
```

#### Windows (CMD)

```bash
.venv\Scripts\activate.bat
```

---

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## Download dos Modelos

### Whisper (automático)

O modelo será baixado automaticamente na primeira execução.

---

### Tradução (HuggingFace)

Também é baixado automaticamente.

Se houver erro 401:

```bash
huggingface-cli login
```

(ou ignore, pois modelos públicos funcionam sem login)

---

### Piper (TTS)

Você precisa baixar manualmente:

 Voz recomendada:

* `pt_BR-jeff-medium`

Coloque na pasta:

```text
models/piper/
```

Exemplo:

```text
models/piper/pt_BR-jeff-medium.onnx
models/piper/pt_BR-jeff-medium.onnx.json
```

---

## Configuração de Áudio (IMPORTANTE)

Este projeto depende de **dois dispositivos de áudio separados**.

### Por quê?

Evita que o sistema capture a própria tradução (eco).

---

### Configuração recomendada

| Função               | Dispositivo |
| -------------------- | ----------- |
| Vídeo (YouTube/Meet) | Fone 1      |
| Tradução (TTS)       | Fone 2      |

---

### Listar dispositivos disponíveis

```bash
python test_output_devices.py
```

---

### Configurar no código

Edite:

```text
config/constants.py
```

```python
CAPTURE_DEVICE_NAME = "Nome do dispositivo do vídeo"
TTS_OUTPUT_DEVICE_NAME = "Nome do dispositivo do TTS"
```

---

### Ajustar no Windows

Ir em:

```text
Configurações > Sistema > Som > Mixer de Volume
```

Definir:

* navegador → dispositivo de captura
* restante → padrão

---

## Executar o projeto

```bash
python app.py
```

---

## Teste de áudio (opcional)

```bash
python test_output_devices.py
```

---

## Problemas comuns

### Nenhum dispositivo loopback encontrado

 Verifique:

* nome correto no `constants.py`
* dispositivo realmente em uso no Windows

---

### Tradução errada ou confusa

 Possível causa:

* sistema capturando o próprio TTS

 Solução:

* usar dispositivos separados

---

### Erro HuggingFace 401

 Solução:

```bash
huggingface-cli login
```

---

### TTS não funciona

 Verifique:

* arquivos do Piper na pasta `models/piper/`
* dependência instalada corretamente

---

## Delay esperado

O sistema possui atraso aproximado de:

 **6 a 8 segundos**

Distribuído entre:

* captura
* transcrição
* tradução
* TTS

---

## Como funciona (resumo)

* áudio é capturado em chunks de 4s
* overlap de 1s para contexto
* texto é traduzido
* dividido em partes menores
* TTS gera áudio por partes
* legenda acompanha a fala

---

## Limitações

* Delay ainda elevado
* TTS não totalmente natural
* Necessidade de configuração manual de áudio
* Sincronização não perfeita com vídeo original



