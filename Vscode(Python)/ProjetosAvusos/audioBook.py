import pyttsx3 # Síntese de fala offline

engine = pyttsx3.init() # Inicializa o motor de conversão de texto para fala

text = "teste de leitura. Você deve ler tudo aqui " # Define a string de texto que será convertida em fala.

engine.setProperty("rate", 215) # Ajusta a velocidade da fala para 150 palavras por minuto.

engine.setProperty("volume", 1.0)  # Define o volume entre 0.0 e 1.0

voices = engine.getProperty("voices")# Obtém as vozes disponíveis
for index, voice in enumerate(voices):
    print(f"Voz {index}: {voice.name} ({voice.languages}, {voice.gender})") # Listar as vozes disponíveis

engine.setProperty("voice", voices[0].id)  # Escolhe a primeira voz (geralmente masculina)
# engine.setProperty("voice", voices[1].id)  # Escolhe a segunda voz (geralmente feminina)

engine.say(text) # Diz o texto armazenado na variável text.

#engine.save_to_file("Este é um teste de áudio.", "teste.mp3")

engine.runAndWait() # Aguarda a execução da fala antes de continuar o código.

engine.stop() # Para o motor de síntese de fala (não é sempre necessário, pois runAndWait() já cuida da execução correta).