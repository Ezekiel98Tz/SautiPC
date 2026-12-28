"""Qt style sheet for the SautiPC desktop shell."""

APP_STYLESHEET = """
QMainWindow, QWidget#appRoot {
    background-color: #F4F1EA;
    color: #17202A;
    font-family: "Segoe UI";
}

QLabel#eyebrow {
    color: #0F766E;
    font-size: 11px;
    font-weight: 700;
}

QLabel#appTitle {
    color: #17202A;
    font-size: 34px;
    font-weight: 700;
}

QLabel#subtitle {
    color: #4B5563;
    font-size: 14px;
}

QFrame#statusCard {
    background-color: #E7F3EC;
    border: 1px solid #B7D9C8;
    border-radius: 14px;
}

QLabel#statusBadge {
    color: #14532D;
    font-size: 11px;
    font-weight: 700;
}

QLabel#statusHeadline {
    color: #14532D;
    font-size: 22px;
    font-weight: 700;
}

QLabel#statusBody {
    color: #335C4B;
    font-size: 13px;
}

QLabel#statusVersion {
    color: #14532D;
    background-color: #CFE7DA;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 700;
    padding: 8px 12px;
}

QFrame#card {
    background-color: #FFFDF8;
    border: 1px solid #DED8CC;
    border-radius: 14px;
}

QLabel#sectionTitle {
    color: #17202A;
    font-size: 16px;
    font-weight: 700;
}

QLabel#muted {
    color: #5C6670;
    font-size: 12px;
}

QLabel#cardLabel {
    color: #6B7280;
    font-size: 11px;
    font-weight: 700;
}

QLabel[class="cardValue"] {
    color: #17202A;
    font-size: 14px;
    font-weight: 600;
}

QLabel[class="cardDetail"] {
    color: #5C6670;
    font-size: 11px;
}

QFrame#stepChip {
    background-color: #FFFDF8;
    border: 1px solid #DED8CC;
    border-radius: 10px;
}

QLabel#stepNumber {
    color: #0F766E;
    font-size: 10px;
    font-weight: 700;
}

QLabel#stepText {
    color: #17202A;
    font-size: 12px;
    font-weight: 600;
}

QLabel#footer {
    color: #6B7280;
    font-size: 11px;
}
"""
