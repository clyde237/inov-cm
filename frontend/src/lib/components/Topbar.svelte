<script lang="ts">
  import { Menu, Bell } from '@lucide/svelte';
  // On pourrait passer le titre en propriété (props) ici
  export let title: string = 'Tableau de bord';
</script>

<header class="h-16 bg-white border-b border-gray-200 flex items-center justify-between px-8 sticky top-0 z-10">
  <!-- Gauche: Titre + Menu Mobile -->
  <div class="flex items-center gap-4">
    <button class="md:hidden text-gray-500 hover:text-orange-500">
      <Menu class="h-6 w-6" />
    </button>
    <h2 class="text-xl font-bold text-gray-800">{title}</h2>
  </div>

  <!-- Droite: Notif et Profil -->
  <div class="flex items-center gap-6">
    <!-- Icone Notification -->
    <button class="relative text-gray-400 hover:text-orange-500 transition-colors">
      <span class="absolute top-0 right-0 h-2 w-2 bg-red-500 rounded-full border-2 border-white"></span>
      <Bell class="h-6 w-6" />
    </button>

    <!-- Profil -->
    <div class="flex items-center gap-3 cursor-pointer hover:bg-gray-50 p-1 rounded-lg transition-colors">
      <div class="text-right hidden sm:block">
        <p class="text-sm font-semibold text-gray-800">Jean Dupont</p>
        <p class="text-xs text-gray-500">Admin</p>
      </div>
      <img 
        src="https://i.pravatar.cc/150?img=11" 
        alt="Photo de profil" 
        class="h-9 w-9 rounded-full object-cover border border-gray-200"
      />
    </div>
  </div>
</header>