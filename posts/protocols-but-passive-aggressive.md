---
title: Protocols, but Passive-Aggressive
date: 2026-12-03
description: An unnecessarily disrespectful compendium of computers attempting to communicate.
tags: networking, protocols, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful compendium of computers attempting to communicate.*

Computers are extraordinarily capable machines. They can perform billions of calculations per second, simulate physical phenomena, and communicate across continents in milliseconds.

Unfortunately, before two computers can communicate, they must agree on how to communicate.

This has resulted in approximately half a century of RFCs, several layers of abstraction, and an entire profession dedicated to determining why two machines cannot see each other.

## I. The OSI Model: Seven Layers of Blame

| Layer            | Description                           |
| ---------------- | ------------------------------------- |
| 7 — Application  | The user's problem.                   |
| 6 — Presentation | Your bytes are formatted incorrectly. |
| 5 — Session      | Are we still talking?                 |
| 4 — Transport    | Did you get that?                     |
| 3 — Network      | Where are you?                        |
| 2 — Data Link    | Who are you?                          |
| 1 — Physical     | Wire.                                 |

The OSI model is particularly useful because it provides seven distinct departments to which responsibility can be delegated.

There is also Layer 8: the user.

And Layer 9: management.

Neither is adequately documented.

## II. Transport: Commitment Issues

| Protocol | Description                                                                    |
| -------- | ------------------------------------------------------------------------------ |
| TCP      | Did you get that? Did you get that? Did you get that?                          |
| UDP      | Sent. Not my problem.                                                          |
| QUIC     | UDP has attended therapy and developed a sense of responsibility.              |
| SCTP     | TCP, but we have several conversations going simultaneously.                   |
| MPTCP    | TCP, but we have abandonment issues and require multiple network connections.  |
| ICMP     | Network infrastructure expressing its dissatisfaction.                         |
| RTP      | Here's your audio. Whether it arrives on time is between you and the universe. |
| RTCP     | A performance review for RTP.                                                  |

### The TCP three-way handshake

```text
Client  -> Server  SYN
Client <-  Server  SYN-ACK
Client  -> Server  ACK
```

Congratulations. Two computers have successfully established that they exist.

They may now begin discussing the actual problem.

### UDP

```text
Client: Here.
Server:
Client: Excellent.
```

UDP is particularly attractive for real-time gaming because information that arrives too late is frequently less useful than information that never arrives at all.

Your packet has been lost. Your character has teleported. The protocol has fulfilled its contractual obligations.

## III. Addressing: Where Do You Live?

| Protocol | Description                                                                                                                                                                                                                                                                                                                               |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| IPv4     | Four numbers. We ran out.                                                                                                                                                                                                                                                                                                                 |
| IPv6     | We will never run out again, and you will never memorize your address again.                                                                                                                                                                                                                                                              |
| ARP      | WHO HAS THIS IP ADDRESS?                                                                                                                                                                                                                                                                                                                  |
| NDP | ARP, but IPv6 has developed a committee. |
| DHCP     | You live here now.                                                                                                                                                                                                                                                                                                                        |
| DHCPv6   | You live here now, unless you've already figured it out yourself.                                                                                                                                                                                                                                                                         |
| SLAAC    | Find your own accommodation.                                                                                                                                                                                                                                                                                                              |
| NAT      | An entire household pretending to be one person.                                                                                                                                                                                                                                                                                          |
| CGNAT    | An entire neighborhood pretending to be one person.                                                                                                                                                                                                                                                                                       |
| STUN     | What do I look like from outside?                                                                                                                                                                                                                                                                                                         |
| TURN     | Fine. I'll carry your packets myself.                                                                                                                                                                                                                                                                                                     |
| ICE      | We have assembled several possible ways of talking. Surely one of them works.                                                                                                                                                                                                                                                             |

IPv4 provides $2^{32} = 4{,}294{,}967{,}296$ addresses.

Humanity responded to exhausting this address space by developing IPv6, an extraordinarily elegant solution.

Humanity then spent decades developing increasingly elaborate methods of avoiding using it.

## IV. Routing: International Relations, but Packets

| Protocol | Description                                                                    |
| -------- | ------------------------------------------------------------------------------ |
| BGP      | Trust me, I know where the internet is.                                        |
| OSPF     | I have constructed a map of the neighborhood.                                  |
| IS-IS    | OSPF's cousin who works at an internet service provider.                       |
| RIP      | That destination is only fourteen routers away. We are still optimistic.       |
| EIGRP    | Routing, but Cisco has entered the conversation.                               |
| MPLS     | Put a sticker on the packet and stop asking questions.                         |
| VRRP     | If I disappear, pretend to be me.                                              |
| HSRP     | If I disappear, pretend to be me. Cisco edition.                               |
| STP      | We have detected a loop. One of these cables must be emotionally disconnected. |
| RSTP     | STP, but we have somewhere to be.                                              |

The internet is fundamentally a collection of independently operated networks exchanging reachability information.

BGP facilitates this arrangement through a sophisticated system of route advertisements, policies, and trust.

The word *trust* is doing considerable work here.

## V. DNS: I Know a Guy

| Protocol or mechanism | Description                                    |
| --------------------- | ---------------------------------------------- |
| DNS                   | I know a guy.                                  |
| Recursive DNS         | I'll ask a guy who knows a guy.                |
| Authoritative DNS     | I am the guy.                                  |
| DNSSEC                | The guy has provided identification.           |
| DoH                   | I asked the guy over HTTPS.                    |
| DoT                   | I asked the guy over TLS.                      |
| mDNS                  | DOES ANYONE IN THIS ROOM KNOW THE GUY?         |
| LLMNR                 | Does anyone know the guy? DNS isn't answering. |
| Dynamic DNS           | The guy keeps moving.                          |

### DNS record types

| Record | Description                                      |
| ------ | ------------------------------------------------ |
| A      | He lives here.                                   |
| AAAA   | He lives here, but the address is enormous.      |
| CNAME  | He goes by another name.                         |
| MX     | Send his mail here.                              |
| TXT    | He has left a note.                              |
| PTR    | Who lives here?                                  |
| NS     | Ask his landlord.                                |
| SOA    | Administrative paperwork.                        |
| SRV    | He's available at this particular establishment. |
| CAA    | Only these people may issue his certificates.    |
| TTL    | Forget what I told you after this many seconds.  |

DNS is a distributed hierarchical naming system that underpins nearly every modern internet service.

It is also, statistically speaking, the first thing a systems administrator should suspect.

It's always DNS.

Except when it isn't.

Then it's probably still DNS.

## VI. HTTP: A Conversation with Customer Service

| Protocol     | Description                                                                             |
| ------------ | --------------------------------------------------------------------------------------- |
| HTTP/1.0     | One request. One response. Goodbye.                                                     |
| HTTP/1.1     | We can remain on the phone.                                                             |
| HTTP/2       | We can discuss multiple problems simultaneously.                                        |
| HTTP/3       | We have moved the conversation to QUIC because TCP was holding up the queue.            |
| HTTPS        | Customer service, but nobody else gets to read the conversation.                        |
| WebSocket    | What if we never hung up?                                                               |
| SSE          | What if I kept talking and you just listened?                                           |
| WebTransport | Web communication, but we would like more control over the transportation arrangements. |
| REST         | HTTP has developed an architectural philosophy.                                         |
| SOAP         | XML has developed an enterprise sales department.                                       |
| GraphQL      | Please provide precisely what I asked for, in precisely this shape.                     |
| gRPC         | Remote procedure calls wearing a protobuf suit.                                         |

### HTTP status codes, translated

| Code                              | Actual meaning                                       |
| --------------------------------- | ---------------------------------------------------- |
| 100 Continue                      | Go on.                                               |
| 101 Switching Protocols           | We are having a different conversation now.          |
| 200 OK                            | Fine.                                                |
| 201 Created                       | I made the thing.                                    |
| 202 Accepted                      | I'll get around to it.                               |
| 204 No Content                    | Done. Nothing further to discuss.                    |
| 301 Moved Permanently             | I moved. Update your contacts.                       |
| 302 Found                         | I'm somewhere else right now.                        |
| 304 Not Modified                  | You already have it. Stop asking.                    |
| 400 Bad Request                   | What are you talking about?                          |
| 401 Unauthorized                  | Who are you?                                         |
| 403 Forbidden                     | I know who you are. No.                              |
| 404 Not Found                     | What thing?                                          |
| 405 Method Not Allowed            | Not like that.                                       |
| 408 Request Timeout               | You took too long.                                   |
| 409 Conflict                      | We have a disagreement.                              |
| 410 Gone                          | It existed. It doesn't anymore. Move on.             |
| 413 Content Too Large             | Absolutely not.                                      |
| 418 I'm a Teapot                  | The server has resigned from conventional computing. |
| 422 Unprocessable Content         | Grammatically correct. Conceptually upsetting.       |
| 429 Too Many Requests             | Stop.                                                |
| 451 Unavailable For Legal Reasons | The lawyers have entered the chat.                   |
| 500 Internal Server Error         | Something has happened. We will not elaborate.       |
| 501 Not Implemented               | We haven't written that part yet.                    |
| 502 Bad Gateway                   | The other guy said something incomprehensible.       |
| 503 Service Unavailable           | Not now.                                             |
| 504 Gateway Timeout               | The other guy isn't answering.                       |
| 505 HTTP Version Not Supported    | We are not having this conversation in that dialect. |

The entire modern web can be reduced to a client asking for something and a server responding with a three-digit expression of its emotional state.

## VII. Cryptography: Trust Issues, Formalized

| Protocol or mechanism | Description                                                                                              |
| --------------------- | -------------------------------------------------------------------------------------------------------- |
| SSL                   | Encryption from a previous geological era.                                                               |
| TLS                   | We would like this conversation to remain private.                                                       |
| TLS 1.3               | We would like this conversation to remain private without spending all afternoon establishing that fact. |
| SSH                   | A remote computer has granted you a terminal and a tremendous amount of responsibility.                  |
| Telnet                | SSH, but everyone can read your password.                                                                |
| IPsec                 | Encryption, but the network administrators must attend several meetings first.                           |
| WireGuard             | What if a VPN configuration file was actually readable?                                                  |
| OpenVPN               | What if a VPN configuration file was an entire academic discipline?                                      |
| Kerberos              | You need a ticket to obtain a ticket.                                                                    |
| OAuth 2.0             | I authorize this application to do something on my behalf.                                               |
| OpenID Connect        | OAuth, but now we can establish who I actually am.                                                       |
| SAML                  | Corporate authentication, sponsored by XML.                                                              |
| JWT                   | Here are my credentials in a format that developers keep mistaking for encryption.                       |
| mTLS                  | Show me your identification. I'll show you mine.                                                         |
| Certificate Authority | A third party has confirmed that you are probably who you claim to be.                                   |

Modern cryptography is largely the science of establishing trust between entities that have no reason to trust each other.

Enterprise authentication is the science of making the user enter the same password into four different browser windows.

## VIII. Email: Distributed Bureaucracy

| Protocol or mechanism | Description                                                               |
| --------------------- | ------------------------------------------------------------------------- |
| SMTP                  | Please deliver this letter.                                               |
| POP3                  | Give me my letters. I may take them with me.                              |
| IMAP                  | My letters live here. I would like to look at them.                       |
| MIME                  | We have discovered attachments.                                           |
| SPF                   | These servers are authorized to send my mail.                             |
| DKIM                  | I signed the letter.                                                      |
| DMARC                 | If the signature and sender don't satisfy my policy, here's what to do.   |
| STARTTLS              | This conversation is becoming private, assuming everyone cooperates.      |
| Exchange ActiveSync   | Email, calendars, contacts, and your employer's administrative ambitions. |

Email is an incredible technological achievement.

A message can traverse multiple independent networks, cross international borders, undergo cryptographic verification, and arrive in your spam folder within seconds.

## IX. File Transfer: Bytes Have Places to Be

| Protocol   | Description                                                                   |
| ---------- | ----------------------------------------------------------------------------- |
| FTP        | One connection for discussing files. Another for actually transferring them.  |
| FTPS       | FTP, but someone remembered encryption.                                       |
| SFTP       | SSH, but we are moving files. Not FTP. Please stop confusing them.            |
| SCP        | Copy, but the destination is over there.                                      |
| TFTP       | FTP without the emotional baggage or most of the features.                    |
| SMB        | Your files live on another computer, and Windows has opinions about it.       |
| NFS        | Your files live on another computer, but Unix would prefer you didn't notice. |
| WebDAV     | HTTP has become a filesystem. This will have consequences.                    |
| rsync      | I refuse to transfer bytes you already possess.                               |
| BitTorrent | Everyone has a little bit of the thing. Let's cooperate.                      |
| IPFS       | I don't care where the thing lives. Here is what the thing hashes to.         |

The fastest file transfer is the one that doesn't happen.

This is the fundamental philosophy of rsync, caching, deduplication, and employees who have discovered that their attachment exceeds the email size limit.

## X. Wi-Fi: Wire, but Unreliable

| Standard or mechanism | Description                                                                        |
| --------------------- | ---------------------------------------------------------------------------------- |
| 802.11b               | Wireless networking has been invented. Please be patient.                          |
| 802.11g               | Wireless networking, but faster.                                                   |
| 802.11n               | What if we had more antennas?                                                      |
| 802.11ac              | What if we had wider channels and more antennas?                                   |
| 802.11ax              | What if the devices could share the available airtime more intelligently?          |
| 802.11be              | What if the devices used multiple links and the router cost as much as a computer? |
| CSMA/CA               | Is anyone talking? No? Excellent. Oh, someone else had the same idea.              |
| WPA2                  | We have agreed not to let everyone read the wireless traffic.                      |
| WPA3                  | We have improved the agreement.                                                    |
| WPS                   | Security, but the marketing department wanted a button.                            |
| 802.1X                | Please provide your credentials before using the network.                          |
| Captive portal        | You are connected to the internet. This statement is administratively premature.   |

Wi-Fi is a sophisticated system for transmitting information using electromagnetic waves.

Its performance is determined by signal strength, channel utilization, interference, antenna design, and whether someone has closed a door.

**Ethernet:** Have you considered wire?

## XI. Bluetooth: A Standards Committee with Attachment Issues

Bluetooth is not one protocol.

Bluetooth is an ecosystem of protocols, profiles, codecs, transports, discovery mechanisms, and devices that insist they are connected while refusing to do anything useful.

| Protocol or profile | Description                                                                                   |
| ------------------- | --------------------------------------------------------------------------------------------- |
| Bluetooth Classic   | Wireless connectivity, established through several formal introductions.                      |
| BLE                 | Bluetooth, but the battery has filed a complaint.                                             |
| SDP                 | What exactly are you capable of doing?                                                        |
| L2CAP               | Several conversations wearing the same Bluetooth connection.                                  |
| RFCOMM              | Serial. But the wire has been removed.                                                        |
| ATT                 | Your attributes are showing.                                                                  |
| GATT                | Your attributes have been organized into a hierarchy.                                         |
| GAP                 | How do we meet?                                                                               |
| A2DP                | I would like to listen to music.                                                              |
| AVRCP               | I would like to pause the music without touching the source device.                           |
| HFP                 | You have enabled your microphone. Your audio quality has been placed on administrative leave. |
| HSP                 | HFP's considerably less ambitious predecessor.                                                |
| SCO                 | Audio has been granted a recurring appointment.                                               |
| eSCO                | Audio has been granted a recurring appointment with some allowance for mistakes.              |
| HID                 | Your keyboard is now wireless. Please remember to charge it.                                  |
| HOGP                | Your keyboard is now wireless, but the battery has been consulted.                            |
| PAN                 | What if Bluetooth was also a network adapter?                                                 |
| LE Audio            | We have decided that wireless audio could be architected better.                              |
| Auracast            | What if Bluetooth audio was a radio station?                                                  |

### Bluetooth audio codecs

| Codec         | Description                                                            |
| ------------- | ---------------------------------------------------------------------- |
| SBC           | The baseline. It works. Usually.                                       |
| AAC           | Your phone has opinions about psychoacoustics.                         |
| aptX          | Bluetooth audio has acquired a trademark.                              |
| aptX HD       | The trademark has acquired additional bits.                            |
| aptX Adaptive | The trademark adapts to its surroundings.                              |
| LDAC          | We would like more bitrate, provided the radio environment cooperates. |
| LC3           | We have become considerably more efficient about this.                 |
| CVSD          | Telephone audio from the depths of history.                            |
| mSBC          | Telephone audio, but the consonants have been partially restored.      |

### A practical Bluetooth debugging session

1. Pair the device.
2. Confirm the device is connected.
3. Discover that connected does not mean operational.
4. Inspect its advertised UUIDs.
5. Query its SDP records.
6. Capture the HCI traffic.
7. Verify the HFP negotiation.
8. Confirm the eSCO connection.
9. Discover that the operating system has independently decided not to use the microphone.
10. Purchase an adapter.

The Bluetooth specification can tell you what two devices are capable of doing.

It cannot necessarily persuade them to do it.

## XII. Real-Time Communication: Time Is a Feature

| Protocol                           | Description                                                                                                            |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| SIP                                | Would you like to have a conversation?                                                                                 |
| SDP — Session Description Protocol | Here are the terms of the conversation. Not to be confused with Bluetooth SDP, because acronyms are apparently scarce. |
| RTP                                | Here is the conversation.                                                                                              |
| SRTP                               | Here is the conversation, privately.                                                                                   |
| RTCP                               | Here is a statistical analysis of the conversation.                                                                    |
| RTSP                               | I would like to control the stream.                                                                                    |
| WebRTC                             | We have combined several networking standards so that two browsers can talk to each other.                             |
| HLS                                | Here is a playlist containing small pieces of the video.                                                               |
| MPEG-DASH                          | Here are several versions of those pieces. Choose according to your circumstances.                                     |
| RTMP                               | The livestreaming industry refuses to let me retire.                                                                   |

A real-time communications stack is an elaborate engineering effort to make a conversation feel as though two people are in the same room.

It is defeated by someone joining the call with their speakers on.

## XIII. Distributed Systems: Agreement Is Expensive

| Protocol or mechanism | Description                                                                          |
| --------------------- | ------------------------------------------------------------------------------------ |
| Raft                  | We have elected someone to make decisions.                                           |
| Paxos                 | We have developed a mathematically rigorous method of disagreeing about decisions.   |
| Two-phase commit      | Is everyone ready? Everyone? Excellent. Commit.                                      |
| Gossip                | I heard something. Tell the others.                                                  |
| MQTT                  | Subscribe to this topic and stop asking me directly.                                 |
| AMQP                  | Your messages have entered a professionally managed queue.                           |
| Kafka                 | Your messages have become permanent historical records, subject to retention policy. |
| Redis Pub/Sub         | I said something. You should have been listening.                                    |
| NTP                   | What time is it, really?                                                             |
| PTP                   | What time is it, *really really?*                                                    |

Distributed systems engineers have discovered that the following are surprisingly difficult:

- Knowing whether another computer is alive.
- Knowing whether another computer received a message.
- Knowing whether two computers agree.
- Knowing what time it is.

These are also the fundamental problems of organizing a group project.

## XIV. Monitoring: Is It Broken Yet?

| Protocol or mechanism        | Description                                                     |
| ---------------------------- | --------------------------------------------------------------- |
| SNMP                         | Please provide your operational statistics.                     |
| SNMPv3                       | Please provide your operational statistics securely this time.  |
| Syslog                       | Something happened. I have written it down.                     |
| NetFlow                      | I have been keeping track of who talks to whom.                 |
| IPFIX                        | NetFlow has acquired an international standard.                 |
| LLDP                         | Hello, neighbor. Here is my business card.                      |
| CDP                          | Hello, neighbor. Here is my Cisco business card.                |
| ICMP Echo                    | Are you alive?                                                  |
| Traceroute                   | Which intermediary is responsible for my suffering?             |
| Prometheus exposition format | Here are my numbers. Please scrape them.                        |
| OpenTelemetry                | We would like all our observability data to agree on something. |

A monitoring system is a sophisticated infrastructure for detecting failures before users report them.

Its primary purpose is occasionally to inform you that the monitoring system itself has failed.

## XV. The Fundamental Laws of Networking

**First law:** Connected does not imply communicating.

**Second law:** Communicating does not imply communicating correctly.

**Third law:** The packet will arrive eventually, unless it doesn't.

**Fourth law:** Every sufficiently complicated networking problem is initially blamed on DNS.

**Fifth law:** Every protocol designed to replace TCP will eventually rediscover why TCP has so many features.

**Sixth law:** The number of abstractions between two devices is inversely proportional to your ability to determine why they aren't communicating.

**Seventh law:** A successful ping proves that you can successfully ping something.

**Eighth law:** The existence of an RFC does not guarantee that anyone has read it.

**Ninth law:** The operating system reserves the right to disregard your perfectly valid hardware configuration.

**Tenth law:** Every wireless networking problem can be made considerably less interesting by introducing a wire.

**Eleventh law:** The documentation will describe what should happen. Wireshark will describe what did happen.

**Twelfth law:** Given enough encapsulation, every protocol can become a payload for another protocol.

---

Humanity has developed systems capable of reliably exchanging information across oceans, through satellites, between billions of independently operated devices, with cryptographically authenticated identities and sophisticated congestion control.

And yet, somewhere, an engineer is staring at a terminal displaying:

```text
Connection refused
```

*Wire. Negotiated.*
