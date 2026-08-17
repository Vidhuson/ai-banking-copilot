import httpx


class NodeClient:

    def __init__(self):
        self.base_url = "http://localhost:5000"
        self.jwt_token = "JWT_TOKEN"  # Replace with your actual JWT

    async def get_profile(self):
        headers = {
            "Authorization": f"Bearer {self.jwt_token}"
        }

        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/api/v1/profile",
                headers=headers,
                timeout=10.0,
            )

        response.raise_for_status()

        print(f"-----------------------------------------")
        print(f"Profile data retrieved: {response.json()}")
        
        return response.json()

    async def update_profile(self, phone_number : str | None = None, address : str | None = None ):
        headers = {
            "Authorization": f"Bearer {self.jwt_token}",
            "content-Type": "application/json"
        }

        data = {}

        if phone_number:
            data["phoneNumber"] = phone_number

        if address:
            data["address"] = address

        async with httpx.AsyncClient() as client:
            response = await client.put(
                f"{self.base_url}/api/v1/profile",
                headers=headers,
                json=data,
                timeout=10.0,
            )

        response.raise_for_status()

        print(f"-----------------------------------------")
        print(f"Profile data updated: {response.json()}")
        
        return response.json()


    async def get_accounts(self): 

        headers = {
            "Authorization": f"Bearer {self.jwt_token}"
        }

        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/api/v1/accounts",
                headers=headers,
                timeout=10.0,
            )

        response.raise_for_status()

        print(f"-----------------------------------------")
        print(f"Account data retrieved: {response.json()}")
        
        return response.json()