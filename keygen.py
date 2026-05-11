import encrypt , os

private_pem, public_pem = encrypt.generate_rsa_keypair()



with open("SERVER_PRIVATE_KEY.txt", "w") as f:
    f.write(private_pem.decode())

with open("AGENT_PUBLIC_KEY.txt", "w") as f:
    f.write(public_pem.decode())

print("[+] Success! The keys have been saved to text files.")