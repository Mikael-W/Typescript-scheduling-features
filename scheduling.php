<?php
// Exemple : php scheduling.php thibaud 2025-12-01
class Schedule
{
    public string $team;
    public string $developer;
    public string $date;

    public function __construct(string $team, string $developer, string $date)
    {
        $this->team = $team;
        $this->developer = $developer;
        $this->date = $date;
    }

    public function __toString(): string
    {
        return "Schedule(team='{$this->team}', developer='{$this->developer}', date='{$this->date}')";
    }
}

class Scheduling
{
    private array $TEAMS = [
        'squad_1' => [
            'lead_devs' => ['alexandre', 'wahid'],
            'developers' => ['thierry', 'xavier', 'guillaume', 'nesrine']
        ],
        'squad_2' => [
            'lead_devs' => ['thibaud', 'jean-christophe'],
            'developers' => ['olivier', 'thierry', 'mustapha', 'lucile']
        ]
    ];

    private array $SCHEDULE = [];

    public function add(string $developer, string $date): bool
    {
        $team = $this->findTeamByDeveloper($developer);

        if (!$team) {
            throw new Exception('Team not found');
        }

        $schedule = new Schedule($team, $developer, $date);
        $this->SCHEDULE[] = $schedule;
        echo "Schedule added\n";
        return true;
    }

    public function list(): void
    {
        foreach ($this->SCHEDULE as $schedule) {
            echo $schedule . "\n";
        }
    }

    private function findTeamByDeveloper(string $developer): ?string
    {
        foreach ($this->TEAMS as $team => $members) {
            if (in_array($developer, $members['lead_devs']) || in_array($developer, $members['developers'])) {
                return $team;
            }
        }
        return null;
    }
}

if (count($argv) !== 3) {
    fwrite(STDERR, "Developer and date are required\n");
    exit(1);
}

$developer = $argv[1];
$date = $argv[2];

$scheduling = new Scheduling();
$scheduling->add($developer, $date);
$scheduling->list();
