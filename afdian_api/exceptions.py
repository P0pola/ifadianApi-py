class AfdApiError(Exception):
    pass


class AfdApiHttpError(AfdApiError):
    pass


class AfdApiResponseError(AfdApiError):
    def __init__(self, ec: int, em: str):
        self.ec = ec
        self.em = em
        super().__init__(f"ec: {ec} em: {em}")
