import os
from data_loader import build_iv_dataset
from plot_surface import plot_iv_surface

RISK_FREE_RATE = 0.04
MAX_EXPIRIES = 8


def main():
    symbol = input("Enter ticker symbol: ").upper().strip() or "AAPL"

    if not os.path.isdir("images"):
        os.makedirs("images")

    df = build_iv_dataset(
        symbol=symbol,
        risk_free_rate=RISK_FREE_RATE,
        max_expiries=MAX_EXPIRIES
    )

    print("\nFinished building IV dataset.")
    print(df.head())
    print(f"\nRows in final dataset: {len(df)}")

    csv_path = f"images/{symbol.lower()}_iv_surface_data.csv"
    html_path = f"images/{symbol.lower()}_iv_surface.html"
    png_path = "images/iv_surface.png"

    df.to_csv(csv_path, index=False)

    fig = plot_iv_surface(df, symbol)
    fig.write_html(html_path)
    fig.write_image(png_path)

    print(f"\nSaved dataset to: {csv_path}")
    print(f"Saved interactive chart to: {html_path}")
    print(f"Saved image to: {png_path}")


if __name__ == "__main__":
    import os
    from data_loader import build_iv_dataset
    from plot_surface import plot_iv_surface

    RISK_FREE_RATE = 0.04
    MAX_EXPIRIES = 8


    def main():
        symbol = input("Enter ticker symbol: ").strip().upper() or "AAPL"

        if not os.path.isdir("images"):
            os.makedirs("images")

        try:
            df = build_iv_dataset(
                symbol=symbol,
                risk_free_rate=RISK_FREE_RATE,
                max_expiries=MAX_EXPIRIES
            )

            print("\nFinished building IV dataset.")
            print(df.head())
            print(f"\nRows in final dataset: {len(df)}")

            csv_path = f"images/{symbol.lower()}_iv_surface_data.csv"
            html_path = f"images/{symbol.lower()}_iv_surface.html"

            df.to_csv(csv_path, index=False)

            fig = plot_iv_surface(df, symbol)
            fig.write_html(html_path)

            print(f"\nSaved dataset to: {csv_path}")
            print(f"Saved interactive chart to: {html_path}")

            try:
                fig.write_image("images/iv_surface.png")
                print("Saved image to: images/iv_surface.png")
            except Exception as e:
                print(f"PNG export failed: {e}")

            fig.show()

        except Exception as e:
            print(f"\nError: {e}")


    if __name__ == "__main__":
        main()