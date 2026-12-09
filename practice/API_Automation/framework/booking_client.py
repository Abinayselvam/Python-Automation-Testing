from API_Automation.framework.base_api import BaseAPI


class BookingClient(BaseAPI):

    def get_booking(self, booking_id):
        return self.get(f"/booking/{booking_id}")

    def create_booking(self, payload):
        return self.post("/booking", data=payload)

    def update_booking(self, booking_id, payload, token):
        return self.put(
            f"/booking/{booking_id}",
            data=payload,
            headers={"Cookie": f"token={token}"}
        )

    def partial_update(self, booking_id, payload, token):
        return self.patch(
            f"/booking/{booking_id}",
            data=payload,
            headers={"Cookie": f"token={token}"}
        )

    def delete_booking(self, booking_id, token):
        return self.delete(
            f"/booking/{booking_id}",
            headers={"Cookie": f"token={token}"}
        )

    def create_token(self, username, password):
        return self.post(
            "/auth",
            data={
                "username": username,
                "password": password
            }
        )