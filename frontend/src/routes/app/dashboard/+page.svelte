<script lang="ts">
    import  { Briefcase, SquareCode, GraduationCap, Tractor } from "@lucide/svelte";
  // Données fictives pour le tableau
  const activities = [
    { id: 1, user: 'Alice Martin', action: 'A créé un nouveau projet', date: 'Il y a 2 min', status: 'Terminé' },
    { id: 2, user: 'Marc Dubois', action: 'A mis à jour son profil', date: 'Il y a 15 min', status: 'En cours' },
    { id: 3, user: 'Sophie Petit', action: 'A supprimé un fichier', date: 'Il y a 1 heure', status: 'Erreur' },
    { id: 4, user: 'Lucas Bernard', action: 'A commenté sur "Design"', date: 'Il y a 3 heures', status: 'Terminé' },
    { id: 5, user: 'Emma Leroy', action: 'A téléchargé le rapport PDF', date: 'Hier', status: 'Terminé' },
  ];
</script>

<!-- Section 1: Les 4 Divs (Statistiques) -->
<section class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
  <!-- Carte 1 -->
<div class="bg-white p-6 rounded-xl shadow-sm border-l-4 border-l-purple-500 flex items-center justify-between">
  <div>
    <p class="text-sm font-medium text-gray-500 mb-1">Inov CGA</p>
    <h3 class="text-2xl font-bold text-gray-800">12</h3>
    <p class="text-sm font-medium text-gray-400 mb-1">Posts ce mois</p>
    
  </div>
  <div class="h-12 w-12 bg-purple-500 rounded-full flex items-center justify-center text-white">
    <Briefcase class="h-6 w-6" />
  </div>
</div>

  <!-- Carte 2 -->
<div class="bg-white p-6 rounded-xl shadow-sm border-l-4 border-l-red-500 flex items-center justify-between">
  <div>
    <p class="text-sm font-medium text-gray-500 mb-1">Inov Tech</p>
    <h3 class="text-2xl font-bold text-gray-800">8</h3>
    <p class="text-sm font-medium text-gray-400 mb-1">Posts ce mois</p>
  </div>
  <div class="h-12 w-12 bg-red-500 rounded-full flex items-center justify-center text-white">
    <SquareCode class="h-6 w-6" />
  </div>
</div>

  <!-- Carte 3 -->
<div class="bg-white p-6 rounded-xl shadow-sm border-l-4 border-l-blue-500 flex items-center justify-between">
  <div>
    <p class="text-sm font-medium text-gray-500 mb-1">Inov Learn</p>
    <h3 class="text-2xl font-bold text-gray-800">15</h3>
    <p class="text-sm font-medium text-gray-400 mb-1">Posts ce mois</p>
  </div>
  <div class="h-12 w-12 bg-blue-500 rounded-full flex items-center justify-center text-white">
    <GraduationCap class="h-6 w-6" />
  </div>
</div>

  <!-- Carte 4 -->
<div class="bg-white p-6 rounded-xl shadow-sm border-l-4 border-l-green-500 flex items-center justify-between">
  <div>
    <p class="text-sm font-medium text-gray-500 mb-1">Inov Agri</p>
    <h3 class="text-2xl font-bold text-gray-800">6</h3>
    <p class="text-sm font-medium text-gray-400 mb-1">Posts ce mois</p>
  </div>
  <div class="h-12 w-12 bg-green-500 rounded-full flex items-center justify-center text-white">
    <Tractor class="h-6 w-6" />
  </div>
</div>
</section>

<!-- Section 2: Tableau des activités récentes -->
<section class="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
  <div class="p-6 border-b border-gray-100 flex justify-between items-center">
    <h3 class="text-lg font-bold text-gray-800">Activités Récentes</h3>
    <button class="text-sm text-orange-500 font-medium hover:underline">Voir tout</button>
  </div>
  
  <div class="overflow-x-auto">
    <table class="w-full text-left text-sm text-gray-600">
      <thead class="bg-gray-50 text-gray-500 font-semibold uppercase text-xs">
        <tr>
          <th class="px-6 py-4">Utilisateur</th>
          <th class="px-6 py-4">Action</th>
          <th class="px-6 py-4">Date</th>
          <th class="px-6 py-4">Statut</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-gray-100">
        {#each activities as activity}
          <tr class="hover:bg-gray-50 transition-colors">
            <td class="px-6 py-4 font-medium text-gray-800">{activity.user}</td>
            <td class="px-6 py-4">{activity.action}</td>
            <td class="px-6 py-4">{activity.date}</td>
            <td class="px-6 py-4">
              <span class="px-3 py-1 rounded-full text-xs font-semibold 
                {activity.status === 'Terminé' ? 'bg-green-100 text-green-600' : 
                  activity.status === 'En cours' ? 'bg-blue-100 text-blue-600' : 'bg-red-100 text-red-600'}">
                {activity.status}
              </span>
            </td>
          </tr>
        {/each}
      </tbody>
    </table>
  </div>

  <!-- Pagination (Visuel) -->
  <div class="p-4 border-t border-gray-100 flex items-center justify-between">
    <span class="text-sm text-gray-500">Affichage 1-5 sur 50</span>
    <div class="flex gap-2">
      <button class="px-3 py-1 border border-gray-300 rounded-md text-sm hover:bg-gray-50 disabled:opacity-50" disabled>Précédent</button>
      <button class="px-3 py-1 bg-orange-500 text-white rounded-md text-sm hover:bg-orange-600">1</button>
      <button class="px-3 py-1 border border-gray-300 rounded-md text-sm hover:bg-gray-50">2</button>
      <button class="px-3 py-1 border border-gray-300 rounded-md text-sm hover:bg-gray-50">3</button>
      <button class="px-3 py-1 border border-gray-300 rounded-md text-sm hover:bg-gray-50">Suivant</button>
    </div>
  </div>
</section>