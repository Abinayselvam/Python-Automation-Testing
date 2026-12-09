# API Test Cases

| ID | Scenario | Expected Result |
|---|---|---|
| API_001 | Get all bookings | 200 |
| API_002 | Create booking | 200 |
| API_003 | Get booking by ID | 200 |
| API_004 | Update booking | 200 |
| API_005 | Partial update | 200 |
| API_006 | Delete booking | 201 |
| API_007 | Get deleted booking | 404 |
| API_008 | Invalid booking ID | 404 |
| API_009 | Invalid authentication | No token |
| API_010 | Update without authentication | 403 |
| API_011 | Delete without authentication | 403 |