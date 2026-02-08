<script lang="ts">
  import { onMount } from 'svelte'; // 1. Import pour charger au démarrage
  import { Search, Filter, Plus, MoreVertical, Eye, Edit, Trash2, Facebook, Linkedin } from '@lucide/svelte';

  // 2. La liste est maintenant vide et réactive
  let posts: Array<{
    id: number; 
    title: string; 
    excerpt: string;
    dept: string; 
    platform: string; 
    status: string;
    date: string;
  }> = [];

  // 3. Fonction pour charger les données depuis Python
  async function loadContents() {
    try {
      const response = await fetch("http://localhost:8000/contents");
      if (response.ok) {
        posts = await response.json();
      } else {
        console.error("Erreur chargement contenus");
      }
    } catch (error) {
      console.error("Impossible de contacter le serveur", error);
    }
  }

  // 4. On lance la fonction automatiquement quand la page s'ouvre
  onMount(() => {
    loadContents();
  });

  // ... tes fonctions utilitaires (getStatusBadge, etc.) restent les mêmes ...
  function getStatusBadge(status: string) {
    switch(status) {
      case 'Publié': return 'bg-green-100 text-green-700 border-green-200';
      case 'Programmé': return 'bg-blue-100 text-blue-700 border-blue-200';
      case 'Brouillon': return 'bg-gray-100 text-gray-700 border-gray-200';
      default: return 'bg-gray-50 text-gray-600';
    }
  }

  function getPlatformIcon(platform: string) {
    return platform === 'Facebook' ? Facebook : Linkedin;
  }

  function viewPost(id: number) { alert(`Voir le post ID: ${id}`); }
  function editPost(id: number) { alert(`Éditer le post ID: ${id}`); }
</script>

<div class="space-y-6">
  <!-- En-tête -->
  <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
    <div>
      <h1 class="text-2xl font-bold text-gray-800">Gestion des Contenus</h1>
      <p class="text-gray-500 text-sm mt-1">Consultez, modifiez et programmez vos publications.</p>
    </div>
    
    <button class="px-4 py-2 bg-orange-500 text-white rounded-lg hover:bg-orange-600 font-medium text-sm flex items-center gap-2 shadow-md hover:shadow-lg transition-all self-start">
      <Plus class="h-4 w-4" />
      Créer un post
    </button>
  </div>

  <!-- Barre d'outils : Recherche et Filtres -->
  <div class="bg-white p-4 rounded-xl shadow-sm border border-gray-200 flex flex-col md:flex-row gap-4 items-center justify-between">
    
    <!-- Recherche -->
    <div class="relative w-full md:w-96">
      <Search class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-4 w-4" />
      <input 
        type="text" 
        placeholder="Rechercher un post..." 
        class="w-full pl-10 pr-4 py-2 bg-gray-50 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500 focus:border-transparent text-sm"
      />
    </div>

    <div class="flex gap-3 w-full md:w-auto">
      <button class="flex-1 md:flex-none px-4 py-2 bg-white border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 text-sm font-medium flex items-center justify-center gap-2 transition-colors">
        <Filter class="h-4 w-4" />
        Filtrer par statut
      </button>
      <button class="flex-1 md:flex-none px-4 py-2 bg-white border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 text-sm font-medium flex items-center justify-center gap-2 transition-colors">
        <Filter class="h-4 w-4" />
        Département
      </button>
    </div>
  </div>

  <!-- Tableau des contenus -->
  <div class="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
    <div class="overflow-x-auto">
      <table class="w-full text-left border-collapse">
        <thead>
          <tr class="bg-gray-50 border-b border-gray-200 text-xs font-semibold text-gray-500 uppercase tracking-wider">
            <th class="px-6 py-4">Titre / Extrait</th>
            <th class="px-6 py-4">Département</th>
            <th class="px-6 py-4">Plateforme</th>
            <th class="px-6 py-4">Statut</th>
            <th class="px-6 py-4 text-right">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-100 text-sm text-gray-700">
          {#each posts as post}
            <tr class="hover:bg-gray-50 transition-colors group">
              
              <!-- Colonne Titre -->
              <td class="px-6 py-4">
                <div class="font-bold text-gray-800">{post.title}</div>
                <div class="text-xs text-gray-500 truncate max-w-xs">{post.excerpt}</div>
              </td>

              <!-- Colonne Département -->
              <td class="px-6 py-4">
                <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium bg-gray-100 text-gray-600">
                  <span class="w-1.5 h-1.5 rounded-full {post.dept === 'Inov Tech' ? 'bg-blue-500' : post.dept === 'Inov CGA' ? 'bg-purple-500' : post.dept === 'Inov Learn' ? 'bg-green-500' : 'bg-orange-500'}"></span>
                  {post.dept}
                </span>
              </td>

              <!-- Colonne Plateforme -->
              <td class="px-6 py-4">
                <div class="flex items-center gap-2">
                  <svelte:component this={getPlatformIcon(post.platform)} class="h-4 w-4 {post.platform === 'Facebook' ? 'text-blue-600' : 'text-blue-800'}" />
                  <span class="font-medium">{post.platform}</span>
                </div>
              </td>

              <!-- Colonne Statut -->
              <td class="px-6 py-4">
                <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border {getStatusBadge(post.status)}">
                  {post.status}
                </span>
              </td>

              <!-- Colonne Actions -->
              <td class="px-6 py-4 text-right">
                <div class="flex items-center justify-end gap-2 opacity-100 md:opacity-0 group-hover:opacity-100 transition-opacity">
                  <button on:click={() => viewPost(post.id)} class="p-2 text-gray-400 hover:text-blue-600 hover:bg-blue-50 rounded-lg transition-colors" title="Voir">
                    <Eye class="h-4 w-4" />
                  </button>
                  <button on:click={() => editPost(post.id)} class="p-2 text-gray-400 hover:text-orange-600 hover:bg-orange-50 rounded-lg transition-colors" title="Éditer">
                    <Edit class="h-4 w-4" />
                  </button>
                  <button class="p-2 text-gray-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-colors" title="Supprimer">
                    <Trash2 class="h-4 w-4" />
                  </button>
                </div>
              </td>
            </tr>
          {/each}
        </tbody>
      </table>
    </div>

    <!-- Pagination simple -->
    <div class="px-6 py-4 border-t border-gray-200 flex items-center justify-between bg-gray-50">
      <span class="text-sm text-gray-500">Affichage 1-4 sur 24</span>
      <div class="flex gap-2">
        <button class="px-3 py-1 border border-gray-300 rounded text-xs text-gray-600 hover:bg-white disabled:opacity-50" disabled>Précédent</button>
        <button class="px-3 py-1 bg-orange-500 text-white rounded text-xs hover:bg-orange-600">1</button>
        <button class="px-3 py-1 border border-gray-300 rounded text-xs text-gray-600 hover:bg-white">2</button>
        <button class="px-3 py-1 border border-gray-300 rounded text-xs text-gray-600 hover:bg-white">3</button>
        <button class="px-3 py-1 border border-gray-300 rounded text-xs text-gray-600 hover:bg-white">Suivant</button>
      </div>
    </div>
  </div>
</div>