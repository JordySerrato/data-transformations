def validate_email(email):

    return "@" in str(email)
def validate_email(email):

    return (
        isinstance(email, str)
        and "@" in email
    )


def validate_nombre(nombre):

    return (
        isinstance(nombre, str)
        and len(nombre.strip()) > 0
    )