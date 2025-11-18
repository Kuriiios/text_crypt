from app.components.crypt import generate_keys, encrypt_message, decrypth_message

private_key, public_key = generate_keys()
text = "Three Rings for the Elven-kings under the sky, Seven for the Dwarf-lords in their halls of stone, Nine for Mortal Men doomed to die, One for the Dark Lord on his dark throne"

def test_encrypt_decrypt():
    assert decrypth_message(encrypt_message(text, public_key), private_key) == text