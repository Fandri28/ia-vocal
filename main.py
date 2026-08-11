from gtts import gTTS

texte = "Bonjour, bienvenue dans mon application de synthèse vocale. je suis etudiant en m2 "

tts = gTTS(
    text=texte,
    lang="fr",
    slow=False
)

tts.save("audio.mp3")

print("Audio generer : audio.mp3")