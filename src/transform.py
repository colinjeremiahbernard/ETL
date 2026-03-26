def transform(df):
    """Transforma os dados em mensagens personalizadas"""
    mensagens = []
    for _, row in df.iterrows():
        msg = (
            f"Olá {row['name']}, sua conta {row['account_number']} "
            f"possui saldo de {row['balance']} e está vinculada ao cartão {row['card_number']}."
        )
        mensagens.append(msg)
    return mensagens

if __name__ == "__main__":
    import extract
    df = extract.extract()
    mensagens = transform(df)
    print("Mensagens transformadas:")
    for m in mensagens:
        print(m)
