**Disclaimer:**  
MAC spoofing may violate network policies. Use this knowledge responsibly and only on networks and devices you own or have permission to test. 

# MAC Authentication Demo

well , i've build a simple demo app that authenticate a user by checking their MAC address, this is for educational purpose only to try perform mac spoofing with guide below and prove that MAC address authentication is not secure that's all.

## How does the app work

- The app retrieves your device's MAC address using Python's `uuid` module.
- It compares your MAC address to a predefined allowed MAC address.
- If the addresses match, you are authenticated; otherwise, you are not allowed.

---

# How to Perform MAC Spoofing on This Demo App

Below are the steps to spoof your MAC address and bypass the authentication in this demo app.

## 1. Find the Allowed MAC Address

- The allowed MAC address is hard-coded in the app. For this demo, it is:
  ```
  12:12:12:12:12:12
  ```

## 2. Check Your Current MAC Address

- Run the app. It will display your current MAC address.
- If it does not match the allowed MAC, you will not be authenticated.

## 3. Change (Spoof) Your MAC Address

### On Linux

1. **Open a terminal.**
2. **Find your network interface name:**
   ```bash
   ip link
   ```
   Look for something like `eth0`, `wlan0`, or `enpXsY`.

3. **Bring the interface down:**
   ```bash
   sudo ip link set <interface> down
   ```

4. **Change the MAC address:**
   ```bash
   sudo ip link set <interface> address 38:f3:ab:27:48:93
   ```

5. **Bring the interface up:**
   ```bash
   sudo ip link set <interface> up
   ```

6. **Verify the change:**
   ```bash
   ip link show <interface>
   ```


## 4. Rerun the Demo App

- After spoofing your MAC address, run the app again.
- The app should now authenticate you as allowed.

![alt text](image.png)
---


**Quick clean:**
- you can just reboot
- `OR` other way you can just reverse the steps 
- `OR` restart network manager `sudo systemctl restart NetworkManager`