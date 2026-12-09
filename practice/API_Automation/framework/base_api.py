class BaseAPI:

    def __init__(self, request):
        self.request = request

    def get(self, endpoint, **kwargs):
        return self.request.get(endpoint, **kwargs)

    def post(self, endpoint, data=None, **kwargs):
        return self.request.post(
            endpoint,
            data=data,
            **kwargs
        )

    def put(self, endpoint, data=None, **kwargs):
        return self.request.put(
            endpoint,
            data=data,
            **kwargs
        )

    def patch(self, endpoint, data=None, **kwargs):
        return self.request.patch(
            endpoint,
            data=data,
            **kwargs
        )

    def delete(self, endpoint, **kwargs):
        return self.request.delete(endpoint, **kwargs)