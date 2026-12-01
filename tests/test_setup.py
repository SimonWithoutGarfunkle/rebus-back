from phonemizer import phonemize


def test_espeak_ng_phonemizes_french():
    assert (
        phonemize("un chat", language="fr-fr", backend="espeak", strip=True) == "œ̃ ʃa"
    )
