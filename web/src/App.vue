<template>
	<div>
		<vue-advanced-chat
			height="calc(100vh - 20px)"
			:current-user-id="currentUserId"
			:rooms="JSON.stringify(rooms)"
			:rooms-loaded="true"
			:messages="JSON.stringify(messages)"
			:messages-loaded="messagesLoaded"
			@send-message="sendMessage($event.detail[0])"
			@fetch-messages="fetchMessages($event.detail[0])"
		/>
	</div>
</template>

<script setup lang="ts">
type Messages = {
  _id: number;
  content: string;
  senderId: string;
  timestamp: string;
  date: string;
};

type Message = { 
  content: string 
}

import { ref, reactive } from 'vue'
import { register } from 'vue-advanced-chat'
register() // vue-advanced-chat の登録

// --- 状態 ---
const currentUserId = ref('1234')

const rooms = ref([
  {
    roomId: '1',
    roomName: 'Room 1',
    avatar: 'https://66.media.tumblr.com/avatar_c6a8eae4303e_512.pnj',
    users: [
      { _id: '1234', username: 'John Doe' },
      { _id: '4321', username: 'John Snow' }
    ]
  },
//   {
//     roomId: '2',
//     roomName: 'Room 2',
//     avatar: 'https://66.media.tumblr.com/avatar_c6a8eae4303e_512.pnj',
//     users: [
//       { _id: '1234', username: 'John Doe' },
//       { _id: '4321', username: 'John Snow' }
//     ]
//   }
])

const messages = ref<Messages[]>([])
const messagesLoaded = ref(false)

// --- メソッド ---

// メッセージ送信
async function sendMessage(message: Message) {
  messages.value.push({
    _id: messages.value.length,
    content: message.content,
    senderId: currentUserId.value,
    timestamp: new Date().toString().substring(16, 21),
    date: new Date().toDateString()
  })

  const response = await fetch('/api/v1/chat/message', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: message.content })
  })
  console.log(response)
  const data = await response.json()
  
  messages.value.push({
    _id: messages.value.length,
    content: data.response,
    senderId: 'bot',
    timestamp: new Date().toString().substring(16, 21),
    date: new Date().toDateString()
  })
  console.log(messages.value)
}

// メッセージ取得（フェイク）
function fetchMessages({ options = {} } = {}) {
  setTimeout(() => {
    if (options.reset) {
      messages.value = addMessages(true)
      console.log("1" + messages.value)
      console.log("2" + options.reset)
    } else {
      // messages.value = [...addMessages(), ...messages.value]
      messagesLoaded.value = true
      // console.log("3" + messages.value)
    }
  })
}

// メッセージ生成
function addMessages(reset: boolean): Messages[] {
  console.log("4" + reset)
  const msgs = []
  for (let i = 0; i < 1; i++) {
    msgs.push({
      _id: reset ? i : messages.value.length + i,
      content: `${reset ? '' : 'paginated'} message ${i + 1}`,
      senderId: '4321',
      username: 'John Doe',
      date: '13 November',
      timestamp: '10:20'
    })
  }
  return msgs
}


// ダミーで新しいメッセージ追加
function addNewMessage() {
  setTimeout(() => {
    messages.value.push({
      _id: messages.value.length,
      content: 'NEW MESSAGE',
      senderId: currentUserId.value,
      timestamp: new Date().toString().substring(16, 21),
      date: new Date().toDateString()
    })
  }, 2000)
}
</script>

<style lang="scss">
body {
	font-family: 'Quicksand', sans-serif;
}
</style>

<!-- <script>
import { register } from 'vue-advanced-chat'
// import { register } from '../../vue-advanced-chat/dist/vue-advanced-chat.es.js'
register()

export default {
	data() {
		return {
			currentUserId: '1234',
			rooms: [
				{
					roomId: '1',
					roomName: 'Room 1',
					avatar: 'https://66.media.tumblr.com/avatar_c6a8eae4303e_512.pnj',
					users: [
						{ _id: '1234', username: 'John Doe' },
						{ _id: '4321', username: 'John Snow' }
					]
				}
			],
			messages: [],
			messagesLoaded: false
		}
	},

	methods: {
		fetchMessages({ options = {} }) {
			setTimeout(() => {
				if (options.reset) {
					this.messages = this.addMessages(true)
				} else {
					this.messages = [...this.addMessages(), ...this.messages]
					this.messagesLoaded = true
				}
				// this.addNewMessage()
			})
		},

		addMessages(reset) {
			const messages = []

			for (let i = 0; i < 30; i++) {
				messages.push({
					_id: reset ? i : this.messages.length + i,
					content: `${reset ? '' : 'paginated'} message ${i + 1}`,
					senderId: '4321',
					username: 'John Doe',
					date: '13 November',
					timestamp: '10:20'
				})
			}

			return messages
		},

		sendMessage(message) {
			this.messages = [
				...this.messages,
				{
					_id: this.messages.length,
					content: message.content,
					senderId: this.currentUserId,
					timestamp: new Date().toString().substring(16, 21),
					date: new Date().toDateString()
				}
			]
		},

		addNewMessage() {
			setTimeout(() => {
				this.messages = [
					...this.messages,
					{
						_id: this.messages.length,
						content: 'NEW MESSAGE',
						senderId: '1234',
						timestamp: new Date().toString().substring(16, 21),
						date: new Date().toDateString()
					}
				]
			}, 2000)
		}
	}
}
</script> -->
