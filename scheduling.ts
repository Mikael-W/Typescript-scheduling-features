// Exemple : node scheduling.ts thibaud 2025-12-01
class Scheduling {
  private static TEAMS = {
    squad_1: {
      lead_devs: ['alexandre', 'wahid'],
      developers: ['thierry', 'xavier', 'guillaume', 'nesrine'],
    },
    squad_2: {
      lead_devs: ['thibaud', 'jean-christophe'],
      developers: ['olivier', 'thierry', 'mustapha', 'lucile'],
    },
  };

  private static SCHEDULE = [];

  public add(developer, date) {
    const team = this.findTeamByDeveloper(developer);

    if (typeof(team) === 'undefined') {
      throw new Error("Team not found");
    }

    const schedule = {
      team,
      developer,
      date: date,
    };

    Scheduling.SCHEDULE.push(schedule);
    console.log('Schedule added');
    return true;
  }

  public list(): void {
    console.log('List', Scheduling.SCHEDULE);
  }

  private findTeamByDeveloper(developer: string) {
    for (const [teamName, members] of Object.entries(Scheduling.TEAMS)) {
      if (
        members.lead_devs.includes(developer) ||
        members.developers.includes(developer)
      ) {
        return teamName;
      }
    }
  }
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const [, , developer, date] = process.argv;

  const scheduling = new Scheduling();
  scheduling.add(developer, date);
  scheduling.list();
}
