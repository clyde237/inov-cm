<script lang="ts">
  import { TrendingUp, MessageSquare, Users, BarChart3, PieChart, Download, Calendar } from '@lucide/svelte';

  // --- État pour le filtre personnalisé ---
  let dateRange = '6mois'; // Valeur par défaut
  let startDate = '';
  let endDate = '';

  // --- Données fictives (KPI et Graphiques) ---
  const kpis = [
    { 
      title: "Portée Totale", 
      value: "145,503", 
      change: "+12%", 
      trend: "up", 
      icon: TrendingUp,
      color: "text-blue-600",
      bgColor: "bg-blue-50"
    },
    { 
      title: "Taux d'Engagement", 
      value: "4.6%", 
      subtitle: "Moyenne pondérée",
      icon: MessageSquare,
      color: "text-purple-600",
      bgColor: "bg-purple-50"
    },
    { 
      title: "Nouveaux Abonnés", 
      value: "+141", 
      change: "+5%", 
      trend: "up",
      subtitle: "Croissance nette",
      icon: Users,
      color: "text-green-600",
      bgColor: "bg-green-50"
    },
  ];

  const reachData = [
    { month: 'Mai', value: 85 },
    { month: 'Juin', value: 60 },
    { month: 'Juil', value: 75 },
    { month: 'Août', value: 50 },
    { month: 'Sept', value: 95 },
    { month: 'Oct', value: 100 },
  ];

  // --- Fonctions ---
  function generateReport() {
    let periodText = "";
    if (dateRange === 'custom') {
      periodText = `du ${startDate} au ${endDate}`;
    } else {
      periodText = dateRange === '6mois' ? "des 6 derniers mois" : "de cette année";
    }
    alert(`Génération du rapport PDF pour la période : ${periodText}`);
  }
</script>

<div class="space-y-6">
  <!-- En-tête avec Bouton Rapport -->
  <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
    <div>
      <h1 class="text-2xl font-bold text-gray-800">Analyse & Rapports</h1>
      <p class="text-gray-500 text-sm mt-1">Suivez les performances de vos publications.</p>
    </div>
    
    <button 
      on:click={generateReport}
      class="px-4 py-2 bg-white border border-orange-500 text-orange-600 hover:bg-orange-50 rounded-lg font-medium text-sm flex items-center gap-2 shadow-sm transition-all self-start md:self-auto"
    >
      <Download class="h-4 w-4" />
      Générer le rapport
    </button>
  </div>

  <!-- Section 1: Les 3 Cartes KPI (Inchangées) -->
  <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    {#each kpis as kpi}
      <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-200 flex items-center justify-between">
        <div>
          <p class="text-sm font-medium text-gray-500 mb-1">{kpi.title}</p>
          <h3 class="text-2xl font-bold text-gray-800">{kpi.value}</h3>
          <div class="flex items-center gap-2 mt-2">
            {#if kpi.change}
              <span class="text-xs font-semibold text-green-600 flex items-center bg-green-50 px-1.5 py-0.5 rounded">
                <TrendingUp class="h-3 w-3 mr-1" />
                {kpi.change}
              </span>
            {/if}
            {#if kpi.subtitle}
              <span class="text-xs text-gray-400">{kpi.subtitle}</span>
            {/if}
          </div>
        </div>
        <div class="h-12 w-12 rounded-full {kpi.bgColor} {kpi.color} flex items-center justify-center">
          <svelte:component this={kpi.icon} class="h-6 w-6" />
        </div>
      </div>
    {/each}
  </div>

  <!-- Section 2: Graphiques -->
  <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
    
    <!-- Graphique 1: Évolution de la portée -->
    <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-200 lg:col-span-2">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
        <h3 class="text-lg font-bold text-gray-800 flex items-center gap-2">
          <BarChart3 class="h-5 w-5 text-orange-500" />
          Évolution de la portée (Impressions)
        </h3>
        
        <!-- Sélecteur de période -->
        <div class="flex flex-col md:flex-row items-start md:items-center gap-3 w-full md:w-auto">
          <select 
            bind:value={dateRange} 
            class="text-sm border-gray-200 rounded-md text-gray-500 focus:ring-orange-500 bg-gray-50 p-2 w-full md:w-auto"
          >
            <option value="6mois">6 derniers mois</option>
            <option value="year">Cette année</option>
            <option value="custom">Personnalisé</option>
          </select>

          <!-- Champs de dates (Conditionnels) -->
          {#if dateRange === 'custom'}
            <div class="flex items-center gap-2 animate-fade-in w-full md:w-auto">
              <div class="relative">
                <Calendar class="absolute left-2 top-1/2 transform -translate-y-1/2 h-3 w-3 text-gray-400" />
                <input 
                  type="date" 
                  bind:value={startDate} 
                  class="pl-7 pr-2 py-1.5 text-xs border border-gray-300 rounded-md focus:ring-orange-500 focus:border-orange-500 w-full"
                />
              </div>
              <span class="text-gray-400 text-xs">à</span>
              <div class="relative">
                <Calendar class="absolute left-2 top-1/2 transform -translate-y-1/2 h-3 w-3 text-gray-400" />
                <input 
                  type="date" 
                  bind:value={endDate} 
                  class="pl-7 pr-2 py-1.5 text-xs border border-gray-300 rounded-md focus:ring-orange-500 focus:border-orange-500 w-full"
                />
              </div>
            </div>
          {/if}
        </div>
      </div>

      <!-- Graphique en barres -->
      <div class="h-64 flex items-end justify-between gap-2 md:gap-4 px-2">
        {#each reachData as data}
          <div class="w-full flex flex-col items-center group">
            <div class="opacity-0 group-hover:opacity-100 transition-opacity mb-2 bg-gray-800 text-white text-xs py-1 px-2 rounded -translate-y-1 absolute pointer-events-none">
              {data.value * 1000} vues
            </div>
            <div 
              class="w-full bg-orange-100 hover:bg-orange-500 rounded-t-lg transition-all duration-300 relative" 
              style="height: {data.value}%;"
            ></div>
            <span class="text-xs text-gray-500 mt-2 font-medium">{data.month}</span>
          </div>
        {/each}
      </div>
    </div>

    <!-- Graphique 2: Répartition par Département (Inchangé) -->
    <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
      <div class="flex items-center justify-between mb-6">
        <h3 class="text-lg font-bold text-gray-800 flex items-center gap-2">
          <PieChart class="h-5 w-5 text-orange-500" />
          Répartition par Département
        </h3>
      </div>

      <div class="flex flex-col items-center">
        <div 
          class="w-40 h-40 rounded-full relative"
          style="background: conic-gradient(
            #3b82f6 0% 40%, 
            #a855f7 40% 70%, 
            #22c55e 70% 90%, 
            #f97316 90% 100% 
          );"
        >
          <div class="absolute inset-4 bg-white rounded-full flex items-center justify-center flex-col">
            <span class="text-2xl font-bold text-gray-800">100%</span>
            <span class="text-[10px] text-gray-500">Total</span>
          </div>
        </div>

        <div class="w-full mt-6 space-y-2">
          <div class="flex items-center justify-between text-sm">
            <div class="flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-blue-500"></span>
              <span class="text-gray-600">Inov Tech</span>
            </div>
            <span class="font-semibold text-gray-800">40%</span>
          </div>
          <div class="flex items-center justify-between text-sm">
            <div class="flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-purple-500"></span>
              <span class="text-gray-600">Inov CGA</span>
            </div>
            <span class="font-semibold text-gray-800">30%</span>
          </div>
          <div class="flex items-center justify-between text-sm">
            <div class="flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-green-500"></span>
              <span class="text-gray-600">Inov Learn</span>
            </div>
            <span class="font-semibold text-gray-800">20%</span>
          </div>
          <div class="flex items-center justify-between text-sm">
            <div class="flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-orange-500"></span>
              <span class="text-gray-600">Inov Agri</span>
            </div>
            <span class="font-semibold text-gray-800">10%</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<style>
  /* Petite animation pour l'apparition des champs de date */
  .animate-fade-in {
    animation: fadeIn 0.3s ease-in-out;
  }
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(-5px); }
    to { opacity: 1; transform: translateY(0); }
  }
</style>