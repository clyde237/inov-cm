<script lang="ts">
  import { ChevronLeft, ChevronRight, Plus, Share2, Calendar as CalendarIcon } from '@lucide/svelte';

  // Fonction utilitaire pour les couleurs selon le département
  function getDeptStyle(dept: string) {
    switch(dept) {
      case 'Inov Tech': return 'bg-blue-50 text-blue-700 border-blue-200 hover:bg-blue-100';
      case 'Inov CGA': return 'bg-purple-50 text-purple-700 border-purple-200 hover:bg-purple-100';
      case 'Inov Learn': return 'bg-green-50 text-green-700 border-green-200 hover:bg-green-100';
      case 'Inov Agri': return 'bg-orange-50 text-orange-700 border-orange-200 hover:bg-orange-100';
      default: return 'bg-gray-50 text-gray-700 border-gray-200';
    }
  }

  // Données (Semaine 42 - Octobre 2023)
  const days = [
    { dayName: 'Lun', date: 16, events: [{ title: 'Quiz IT', dept: 'Inov Tech', time: '10:00' }] },
    { dayName: 'Mar', date: 17, events: [{ title: 'Fiscaulté', dept: 'Inov CGA', time: '14:00' }] },
    { dayName: 'Mer', date: 18, events: [] },
    { 
      dayName: 'Jeu', 
      date: 19, 
      events: [
        { title: 'Nouveau Certif', dept: 'Inov Learn', time: '09:00' },
        { title: 'Culture Tech', dept: 'Inov Tech', time: '16:30' }
      ] 
    },
    { dayName: 'Ven', date: 20, events: [{ title: 'Cas Client', dept: 'Inov Tech', time: '11:00' }] },
    { dayName: 'Sam', date: 21, events: [] },
    { dayName: 'Dim', date: 22, events: [] },
  ];

  function addPost() { alert('Ajouter un post'); }
  function publishSelection() { alert('Publier la sélection'); }
</script>

<div class="flex flex-col h-full space-y-6">
  <!-- En-tête de la page -->
  <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
    <div>
      <h1 class="text-2xl font-bold text-gray-800 flex items-center gap-2">
        <CalendarIcon class="h-6 w-6 text-orange-500" />
        Calendrier Éditeur
      </h1>
      <p class="text-gray-500 text-sm mt-1">Planifiez et gérez vos publications par département.</p>
    </div>
    
    <div class="flex gap-3 shrink-0">
      <button on:click={publishSelection} class="px-4 py-2 bg-white border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 font-medium text-sm flex items-center gap-2 transition-all shadow-sm whitespace-nowrap">
        <Share2 class="h-4 w-4" />
        Publier la sélection
      </button>
      <button on:click={addPost} class="px-4 py-2 bg-orange-500 text-white rounded-lg hover:bg-orange-600 font-medium text-sm flex items-center gap-2 transition-all shadow-md hover:shadow-lg whitespace-nowrap">
        <Plus class="h-4 w-4" />
        Ajouter un post
      </button>
    </div>
  </div>

  <!-- Barre de navigation du Calendrier -->
  <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-4">
    <div class="flex items-center justify-between">
      <div class="flex items-center gap-2">
        <button class="p-2 hover:bg-orange-50 rounded-full text-gray-600 hover:text-orange-600 transition-colors shrink-0">
          <ChevronLeft class="h-5 w-5" />
        </button>
        <div class="text-center min-w-45">
          <h2 class="text-lg font-bold text-gray-800 leading-tight">Octobre 2023</h2>
          <p class="text-xs text-gray-500 font-medium">Semaine 42</p>
        </div>
        <button class="p-2 hover:bg-orange-50 rounded-full text-gray-600 hover:text-orange-600 transition-colors shrink-0">
          <ChevronRight class="h-5 w-5" />
        </button>
      </div>

      <!-- Indicateur de département (Légende) -->
      <div class="hidden md:flex items-center gap-4 text-xs text-gray-500">
        <div class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-blue-500"></span> Inov Tech</div>
        <div class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-purple-500"></span> Inov CGA</div>
        <div class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-green-500"></span> Inov Learn</div>
      </div>
    </div>
  </div>

  <!-- Grille du Calendrier -->
  <!-- overflow-x-auto gère le scroll horizontal -->
  <div class="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden flex-1 overflow-x-auto">
    
    <!-- 
       min-w-[1100px] FORCE la largeur minimale. 
       Si l'écran est plus petit, le parent (overflow-x-auto) active la scrollbar.
       h-[600px] donne une hauteur fixe agréable sur desktop.
    -->
    <div class="min-w-275 h-150 grid grid-cols-7">
      
      <!-- En-têtes des jours (Lun...Dim) -->
      {#each days as day, i}
        <div class="bg-gray-50 border-b border-r border-gray-200 p-3 text-center shrink-0 last:border-r-0">
          <span class="block text-xs font-bold text-gray-500 uppercase tracking-wider">{day.dayName}</span>
        </div>
      {/each}

      <!-- Contenu des jours -->
      {#each days as day}
        <div class="relative h-full min-w-0 border-r border-b border-gray-200 last:border-r-0 p-2 hover:bg-gray-50 transition-colors group">
          
          <!-- Numéro du jour -->
          <div class="flex justify-between items-start mb-2 shrink-0">
            <span class="text-sm font-semibold text-gray-700 w-7 h-7 flex items-center justify-center rounded-full {day.date === 19 ? 'bg-orange-500 text-white' : ''}">
              {day.date}
            </span>
            <!-- Bouton + caché au survol -->
            <button class="opacity-0 group-hover:opacity-100 transition-opacity text-gray-400 hover:text-orange-500 p-1 rounded hover:bg-orange-50 shrink-0">
              <Plus class="h-4 w-4" />
            </button>
          </div>

          <!-- Liste des événements -->
          <div class="space-y-2 overflow-y-auto custom-scrollbar h-[calc(100%-40px)]">
            {#each day.events as event}
              <!-- truncate empêche le texte de déborder -->
              <div class="border rounded-md px-2 py-1.5 text-xs cursor-pointer hover:shadow-md transition-all {getDeptStyle(event.dept)}">
                <div class="font-bold truncate leading-tight">{event.title}</div>
                <div class="text-[10px] opacity-75 mt-0.5 flex items-center gap-1">
                  <span>{event.time}</span>
                  <span>•</span>
                  <span class="truncate">{event.dept}</span>
                </div>
              </div>
            {/each}
          </div>
        </div>
      {/each}
    </div>
  </div>
</div>

<style>
  /* Style pour une scrollbar fine et élégante si besoin */
  .custom-scrollbar::-webkit-scrollbar {
    width: 6px;
  }
  .custom-scrollbar::-webkit-scrollbar-track {
    background: transparent;
  }
  .custom-scrollbar::-webkit-scrollbar-thumb {
    background-color: #cbd5e1;
    border-radius: 20px;
  }
</style>