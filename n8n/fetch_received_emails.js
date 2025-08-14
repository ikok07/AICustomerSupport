import { ImapFlow } from "imapflow"
import {simpleParser} from "mailparser"

const client = new ImapFlow({
    host: "imap.hostinger.com",
    port: 993,
    secure: true,
    auth: {
        user: "",
        pass: ""
    }
})

async function main() {
    await client.connect();

    const lock = await client.getMailboxLock("INBOX");
    try {
        const messages = await client.fetchAll(
            {
                subject: "#support-"
            },
            {
                source: true
            }
        )
        for (const message of messages) {
            const parsedEmail = await simpleParser(message.source)
            console.log({id: message.id, body: parsedEmail})
        }
    } finally {
        lock.release()
    }

    await client.logout()
}

main()