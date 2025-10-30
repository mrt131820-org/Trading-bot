import os

credentials = {
  "client_id": os.getenv("CLIENT_ID", "xxxx"),
  "client_secret": os.getenv("CLIENT_SECRET"),
  "redirect_uri": os.getenv("REDIRECT_URI"),
  "refresh_token": os.getenv("REFRESH_TOKEN"),
  "access_token": os.getenv("TOKEN","eyJ0eXAiOiJKV1QiLCJrZXlfaWQiOiJza192MS4wIiwiYWxnIjoiSFMyNTYifQ.eyJzdWIiOiI0MDY4NzkiLCJqdGkiOiI2OGYwNjU5ZTk2MDkzMTY0NDZlYjI0ZWIiLCJpc011bHRpQ2xpZW50IjpmYWxzZSwiaXNQbHVzUGxhbiI6ZmFsc2UsImlhdCI6MTc2MDU4NTExOCwiaXNzIjoidWRhcGktZ2F0ZXdheS1zZXJ2aWNlIiwiZXhwIjoxNzYwNjUyMDAwfQ.moIe7yVuA_cmaVGzWgeTtc1J9vGRafwWCqWC5MoHIes"),

  "access_token_buy": os.getenv("TOKEN_BUY","eyJ0eXAiOiJKV1QiLCJrZXlfaWQiOiJza192MS4wIiwiYWxnIjoiSFMyNTYifQ.eyJzdWIiOiJCSzM4ODAiLCJqdGkiOiI2OGY5YjBlYTc2MWFiNzRiODYyYjM0M2YiLCJpc011bHRpQ2xpZW50IjpmYWxzZSwiaXNQbHVzUGxhbiI6ZmFsc2UsImlhdCI6MTc2MTE5NDIxOCwiaXNzIjoidWRhcGktZ2F0ZXdheS1zZXJ2aWNlIiwiZXhwIjoxNzYxMjU2ODAwfQ.R7_kP1xKtljPXn-uk9gMNfvRekKnEEP0-Zz8vdTerLQ"),
  
  "sandbox_client_id": os.getenv("SANDBOX_CLIENT_ID"),
  "sandbox_client_secret": os.getenv("SANDBOX_CLIENT_SECRET"),
  "sandbox_redirect_uri": os.getenv("SANDBOX_REDIRECT_URI"),
  "sandbox_code": os.getenv("SANDBOX_CODE"),
  "sandbox_access_token": os.getenv("SANDBOX_ACCESS_TOKEN"),
  "mode": os.getenv("MODE", "production")  # Change to "production" for live trading
}