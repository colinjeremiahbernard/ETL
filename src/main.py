import extract
import transform
import load

def main():
    # Extração
    df = extract.extract()

    # Transformação
    mensagens = transform.transform(df)

    # Carregamento (passar df e mensagens)
    load.load(df, mensagens)

if __name__ == "__main__":
    main()
    print("Pipeline ETL concluído com sucesso!")

