# TIOS System Routines

The Texas TI Operating System (TIOS) on the TI-83 Plus and TI-84 Plus (monochrome) provides a large number of system routines that can be called by assembly programs. These routines perform a wide variety of functions, such as manipulating the display, handling input, managing memory, and performing mathematical operations. *(These `B_CALL` entry points are for monochrome Z80 models; if you're programming a colour TI-84 Plus CE, see the [Models & TI-84+ CE Guide](/models-and-ce).)*

The menu on the left lists all available routines, categorised by their functionality.

Below is a list of all routines, sorted alphabetically.


<script setup>

    // console.log(useData().theme._value);

    // Fetch a list of all routines from the sidebar configuration (which is listed by category) and store it in a variable called `list`. 
    let list = useData().theme._value.sidebar['/tios-system/'][1].items
        .filter(cat => cat.items) // filter out categories that don't have items
        .flatMap(cat => cat.items)
        .sort((a, b) => a.text.localeCompare(b.text));

    // console.log('list', list);

</script>

<!-- Print the list of routines -->
<div style="column-width: 10em">
    <template v-for="routine in list">
        <a :href="routine.link">{{ routine.text }}</a><br>
    </template>
</div>
