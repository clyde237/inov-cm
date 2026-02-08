<script lang="ts">
  import { Search, Send, MoreVertical, Facebook, Linkedin, Reply } from '@lucide/svelte';

  // --- Types et Données ---
  interface Contact {
    id: number;
    name: string;
    platform: 'Facebook' | 'LinkedIn';
    avatar: string;
    lastMessage: string;
    time: string;
    unread: number;
    messages: Array<{ id: number, text: string, isMe: boolean, time: string }>;
  }

  const contacts: Contact[] = [
    {
      id: 1,
      name: 'Marc Doe',
      platform: 'LinkedIn',
      avatar: 'https://i.pravatar.cc/150?img=12',
      lastMessage: "Excellent analyse sur la cybersécurité...",
      time: '10:30',
      unread: 1,
      messages: [
        { id: 1, text: "Bonjour, j'ai vu votre post sur les erreurs cybersécurité.", isMe: false, time: '10:28' },
        { id: 2, text: "C'est très intéressant, avez-vous des ressources pour approfondir le point 3 ?", isMe: false, time: '10:30' }
      ]
    },
    {
      id: 2,
      name: 'Sarah Koné',
      platform: 'Facebook',
      avatar: 'https://i.pravatar.cc/150?img=5',
      lastMessage: "Merci pour la réponse rapide !",
      time: 'Hier',
      unread: 0,
      messages: [
        { id: 1, text: "Puis-je avoir plus d'infos sur la formation ?", isMe: false, time: 'Hier' },
        { id: 2, text: "Bien sûr Sarah, je vous envoie le lien par MP.", isMe: true, time: 'Hier' },
        { id: 3, text: "Merci pour la réponse rapide !", isMe: false, time: 'Hier' }
      ]
    },
    {
      id: 3,
      name: 'Jean Dupont',
      platform: 'LinkedIn',
      avatar: 'https://i.pravatar.cc/150?img=8',
      lastMessage: "Les dates de la formation ont changé ?",
      time: 'Lundi',
      unread: 0,
      messages: [
        { id: 1, text: "Les dates de la formation ont changé ?", isMe: false, time: 'Lundi' }
      ]
    },
  ];

  // --- État ---
  let selectedContact = contacts[0];
  let messageText = '';

  function selectContact(contact: Contact) {
    selectedContact = contact;
  }

  function sendMessage() {
    if (!messageText.trim()) return;
    
    // Ajouter le message à la conversation actuelle
    selectedContact.messages.push({
      id: Date.now(),
      text: messageText,
      isMe: true,
      time: 'Maintenant'
    });
    
    // Mettre à jour le dernier message dans la liste
    selectedContact.lastMessage = messageText;
    selectedContact.time = 'Maintenant';
    
    // Vider l'input
    messageText = '';
    
    // Simulation d'une réponse auto après 2 secondes
    setTimeout(() => {
      selectedContact.messages.push({
        id: Date.now() + 1,
        text: "Merci pour votre message ! Un agent va vous répondre sous peu.",
        isMe: false,
        time: 'Maintenant'
      });
    }, 1500);
  }

  function getPlatformIcon(platform: string) {
    return platform === 'Facebook' ? Facebook : Linkedin;
  }
  
  function getPlatformColor(platform: string) {
    return platform === 'Facebook' ? 'text-blue-600 bg-blue-50' : 'text-blue-800 bg-blue-50';
  }
</script>

<div class="flex flex-col h-full">
  <!-- En-tête -->
  <div class="mb-4">
    <h1 class="text-2xl font-bold text-gray-800">Boîte de réception</h1>
    <p class="text-gray-500 text-sm mt-1">Gérez vos interactions Facebook et LinkedIn.</p>
  </div>

  <!-- Conteneur Principal (Chat) -->
  <div class="bg-white rounded-xl shadow-sm border border-gray-200 flex overflow-hidden h-[calc(100vh-200px)]">
    
    <!-- Colonne Gauche : Liste des contacts -->
    <div class="w-80 border-r border-gray-200 flex flex-col bg-white">
      <!-- Recherche -->
      <div class="p-4 border-b border-gray-100">
        <div class="relative">
          <Search class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-4 w-4" />
          <input type="text" placeholder="Rechercher une conversation..." class="w-full pl-9 pr-4 py-2 bg-gray-50 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-orange-500" />
        </div>
      </div>

      <!-- Liste -->
      <div class="flex-1 overflow-y-auto custom-scrollbar">
        {#each contacts as contact}
          <div 
            on:click={() => selectContact(contact)}
            class="flex items-center gap-3 p-4 cursor-pointer hover:bg-gray-50 transition-colors border-b border-gray-50 {selectedContact.id === contact.id ? 'bg-orange-50 hover:bg-orange-50 border-l-4 border-l-orange-500' : 'border-l-4 border-l-transparent'}"
          >
            <div class="relative">
              <img src={contact.avatar} alt={contact.name} class="w-10 h-10 rounded-full object-cover" />
              <!-- Indicateur en ligne (petit point vert) -->
              <span class="absolute bottom-0 right-0 w-3 h-3 bg-green-500 border-2 border-white rounded-full"></span>
            </div>
            
            <div class="flex-1 min-w-0">
              <div class="flex justify-between items-baseline mb-1">
                <h4 class="text-sm font-bold text-gray-900 truncate">{contact.name}</h4>
                <span class="text-xs text-gray-400 whitespace-nowrap">{contact.time}</span>
              </div>
              <div class="flex items-center justify-between">
                <p class="text-xs text-gray-500 truncate pr-2">{contact.lastMessage}</p>
                {#if contact.unread > 0}
                  <span class="bg-orange-500 text-white text-[10px] font-bold px-1.5 py-0.5 rounded-full min-w-[1.25rem] text-center">
                    {contact.unread}
                  </span>
                {/if}
              </div>
            </div>
          </div>
        {/each}
      </div>
    </div>

    <!-- Colonne Droite : Zone de Chat -->
    <div class="flex-1 flex flex-col bg-white relative">
      
      <!-- Header du Chat -->
      <div class="p-4 border-b border-gray-200 flex items-center justify-between bg-white shadow-sm z-10">
        <div class="flex items-center gap-3">
          <img src={selectedContact.avatar} alt="" class="w-8 h-8 rounded-full object-cover" />
          <div>
            <h3 class="text-sm font-bold text-gray-800 flex items-center gap-2">
              {selectedContact.name}
              <span class="flex items-center gap-1 px-2 py-0.5 rounded text-[10px] font-medium uppercase {getPlatformColor(selectedContact.platform)}">
                <svelte:component this={getPlatformIcon(selectedContact.platform)} class="h-3 w-3" />
                {selectedContact.platform}
              </span>
            </h3>
            <p class="text-xs text-green-600 flex items-center gap-1">
              <span class="w-1.5 h-1.5 rounded-full bg-green-500"></span>
              En ligne
            </p>
          </div>
        </div>
        <button class="text-gray-400 hover:text-gray-600">
          <MoreVertical class="h-5 w-5" />
        </button>
      </div>

      <!-- Messages -->
      <div class="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-50/50 custom-scrollbar">
        {#each selectedContact.messages as msg}
          <div class="flex {msg.isMe ? 'justify-end' : 'justify-start'}">
            <div class="flex flex-col {msg.isMe ? 'items-end' : 'items-start'} max-w-[75%]">
              
              <!-- Bulle de message -->
              <div class="px-4 py-2.5 rounded-2xl text-sm shadow-sm relative group
                {msg.isMe ? 'bg-orange-500 text-white rounded-br-none' : 'bg-white text-gray-800 border border-gray-200 rounded-bl-none'}">
                {msg.text}
                
                <!-- Info de réaction (cachée au survol) -->
                <div class="absolute -top-6 {msg.isMe ? 'right-0' : 'left-0'} opacity-0 group-hover:opacity-100 transition-opacity flex gap-1 bg-white shadow-md rounded-lg px-2 py-1 border border-gray-100">
                  <button class="text-gray-400 hover:text-orange-500"><Reply class="h-3 w-3" /></button>
                  <button class="text-gray-400 hover:text-red-500">👍</button>
                </div>
              </div>

              <!-- Heure -->
              <span class="text-[10px] text-gray-400 mt-1 px-1">{msg.time}</span>
            </div>
          </div>
        {/each}
      </div>

      <!-- Zone de saisie -->
      <div class="p-4 border-t border-gray-200 bg-white">
        <div class="flex items-end gap-3 bg-gray-50 p-2 rounded-xl border border-gray-200 focus-within:ring-2 focus-within:ring-orange-500 focus-within:border-transparent transition-all">
          <button class="p-2 text-gray-400 hover:text-gray-600 rounded-lg hover:bg-gray-200 transition-colors">
            <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" /></svg>
          </button>
          
          <textarea 
            bind:value={messageText}
            placeholder="Écrivez votre réponse..." 
            rows="1"
            class="flex-1 bg-transparent border-none focus:ring-0 text-sm text-gray-700 resize-none py-2 max-h-32"
            on:keydown={(e) => e.key === 'Enter' && !e.shiftKey && sendMessage()}
          ></textarea>
          
          <button 
            on:click={sendMessage}
            disabled={!messageText.trim()}
            class="p-2 bg-orange-500 text-white rounded-lg hover:bg-orange-600 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-sm">
            <Send class="h-4 w-4" />
          </button>
        </div>
      </div>

    </div>
  </div>
</div>

<style>
  .custom-scrollbar::-webkit-scrollbar { width: 6px; }
  .custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
  .custom-scrollbar::-webkit-scrollbar-thumb { background-color: #cbd5e1; border-radius: 20px; }
</style>