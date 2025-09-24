export interface Test {
    id: string;
    name: string;
    result: string;
    unit: string;
}

export interface NormalizedTest {
    name: string;
    value: string;
    unit: string;
}

export interface Summary {
    patientName: string;
    reportDate: string;
    tests: NormalizedTest[];
    overallSummary: string;
}