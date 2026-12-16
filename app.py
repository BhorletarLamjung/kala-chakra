
import streamlit as st

YUGAS = (
    ("Satya Yuga (Krita)", "सत्य युग", 4),
    ("Treta Yuga", "त्रेता युग", 3),
    ("Dvapara Yuga (Dwapar)", "द्वापर युग", 2),
    ("Kali Yuga", "कलि युग", 1),
)
BASE_YEARS = 432_000
MAHAYUGA = BASE_YEARS * sum(weight for _, _, weight in YUGAS)
BRAHMA_DAY = 1_000 * MAHAYUGA


def locate_yuga(elapsed_years):
    """Return the yuga name and years elapsed within it."""
    for name, _, weight in YUGAS:
        duration = weight * BASE_YEARS
        if elapsed_years < duration:
            return name, elapsed_years
        elapsed_years -= duration
    raise ValueError("The year must fall within one Mahayuga.")


def main():
    st.set_page_config(page_title="Yuga Explorer", page_icon="🪷")
    st.title("Yuga Explorer")
    st.caption("Traditional Hindu cosmology · durations in human years")

    first, second = st.columns(2)
    first.metric("One Mahayuga", f"{MAHAYUGA:,} years")
    second.metric("One daytime of Brahmā", f"{BRAHMA_DAY:,} years")

    ages, kalpa = st.tabs(["The four yugas", "Brahmā’s day and night"])

    with ages:
        st.markdown("A **Mahayuga** is one complete cycle of the four yugas. "
                    "Their durations follow the ratio **4 : 3 : 2 : 1**.")
        st.table([
            {
                "Yuga": name,
                "देवनागरी": devanagari,
                "Human years": f"{weight * BASE_YEARS:,}",
                "Share of cycle": f"{10 * weight}%",
            }
            for name, devanagari, weight in YUGAS
        ])
        st.subheader("Explore a year in the cycle")
        elapsed = st.number_input(
            "Years since the start of the Mahayuga",
            min_value=0,
            max_value=MAHAYUGA - 1,
            value=0,
            step=1,
            help="Year 0 is the start of Satya Yuga.",
        )
        name, within = locate_yuga(elapsed)
        st.info(f"**{name}** · {within:,} years since this yuga began.")
        st.progress(elapsed / MAHAYUGA, text=f"{elapsed:,} years into the Mahayuga")

    with kalpa:
        st.markdown(
            "One daytime of Brahmā, called a **kalpa**, spans **1,000 Mahayugas**. "
            "The night lasts another 1,000 Mahayugas. Together they span "
            "**8,640,000,000 human years**."
        )
        count = st.slider("Number of Mahayugas", 0, 2_000, 1_000)
        st.metric("Equivalent human years", f"{count * MAHAYUGA:,}")
        fraction = count / 1_000
        st.caption(f"Equivalent to {fraction:g} times the length of Brahmā’s daytime.")

    with st.expander("Sources"):
        st.markdown(
            "- [Vishnu Purana, Book I, Chapter III](https://getgnosis.app/read/vishnu-purana/3/) "
            "describes the four ages and their durations.\n"
            "- [Bhagavad Gita 8.17](https://heritage.iitk.ac.in/SBG/8.17) "
            "describes the equal lengths of Brahmā’s day and night."
        )


if __name__ == "__main__":
    main()
